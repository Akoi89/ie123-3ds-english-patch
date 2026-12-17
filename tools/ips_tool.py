#!/usr/bin/env python3
"""Make, apply and inspect IPS patches.

Luma3DS applies an IPS file named code.ips to a title's code.bin at boot
(luma/titles/<title id>/code.ips), so a code change can ship as a small patch
instead of a whole executable. This tool is a plain IPS implementation with the
checks I wanted while building one:

  make   ORIGINAL MODIFIED OUT.ips   write the smallest-ish IPS that turns one into the other
  apply  ORIGINAL PATCH.ips OUT      apply a patch (refuses to overwrite OUT)
  info   PATCH.ips [--records]       count records, show the bytes and ranges touched

Format: "PATCH", then records of a 3 byte big-endian offset and a 2 byte
size followed by that many bytes. A size of 0 means a run: 2 byte count and one
fill byte. "EOF" ends the file, optionally followed by a 3 byte truncate size.

Two traps the maker avoids:
  * a record may not start at offset 0x454F46, because those three bytes read
    as "EOF" and end the patch early. The maker starts such a record one byte
    earlier.
  * IPS offsets are 24 bit, so nothing past 16 MiB can be patched. code.bin is
    far smaller than that, but the maker checks.

If MODIFIED is longer, the extra bytes go in as records past the end. If it is
shorter, the maker adds the truncate size after EOF. Not every patcher reads
that, so a code.bin patch should keep the file size.
"""
import argparse
import os
import struct
import sys

MAGIC = b'PATCH'
EOF = b'EOF'
EOF_OFFSET = 0x454F46
MAX_OFFSET = 0xFFFFFF
MAX_CHUNK = 0xFFFF
RLE_MIN = 9          # a run shorter than this is cheaper written out


def parse(data):
    """Return (records, truncate). Each record is (offset, bytes)."""
    if not data.startswith(MAGIC):
        raise SystemExit('not an IPS file (no PATCH header)')
    pos, recs = 5, []
    while True:
        if data[pos:pos + 3] == EOF:
            pos += 3
            trunc = None
            if len(data) - pos >= 3:
                trunc = int.from_bytes(data[pos:pos + 3], 'big')
            return recs, trunc
        if pos + 5 > len(data):
            raise SystemExit('IPS ends without EOF')
        off = int.from_bytes(data[pos:pos + 3], 'big')
        size = struct.unpack_from('>H', data, pos + 3)[0]
        pos += 5
        if size:
            recs.append((off, data[pos:pos + size]))
            pos += size
        else:
            count = struct.unpack_from('>H', data, pos)[0]
            recs.append((off, data[pos + 2:pos + 3] * count))
            pos += 3


def apply(orig, data):
    recs, trunc = parse(data)
    out = bytearray(orig)
    for off, chunk in recs:
        if off + len(chunk) > len(out):
            out.extend(b'\0' * (off + len(chunk) - len(out)))
        out[off:off + len(chunk)] = chunk
    if trunc is not None:
        del out[trunc:]
    return bytes(out)


def diff_ranges(a, b):
    """Yield (start, end) of every run where b differs from a (or runs past a)."""
    n = len(b)
    i = 0
    while i < n:
        if i < len(a) and a[i] == b[i]:
            i += 1
            continue
        j = i
        # Close the run at the first stretch of 6 equal bytes: a record header
        # costs 5, so shorter equal gaps are cheaper kept inside one record.
        while j < n:
            if j < len(a) and a[j] == b[j]:
                k = j
                while k < n and k < len(a) and a[k] == b[k] and k - j < 6:
                    k += 1
                if k - j >= 6 or k >= n:
                    break
                j = k
            else:
                j += 1
        yield i, j
        i = j


def emit(out, off, chunk):
    """Write chunk at off as plain or run records, avoiding the EOF offset."""
    n = len(chunk)
    i = 0
    while i < n:
        start = off + i
        if start == EOF_OFFSET:
            # Only reachable at the start of the chunk; make() then starts the
            # range one byte earlier.
            raise ValueError('record at EOF offset')
        # Is there a run here worth encoding?
        run = 1
        while i + run < n and chunk[i + run] == chunk[i] and run < MAX_CHUNK:
            run += 1
        if off + i + run == EOF_OFFSET and i + run < n:
            run -= 1          # so the next record does not start at EOF
        if run >= RLE_MIN:
            out += start.to_bytes(3, 'big') + b'\0\0' + struct.pack('>H', run) + chunk[i:i + 1]
            i += run
            continue
        # Plain record up to the next worthwhile run or the size limit.
        j = i
        while j < n and j - i < MAX_CHUNK:
            r = 1
            while j + r < n and chunk[j + r] == chunk[j] and r < RLE_MIN:
                r += 1
            if r >= RLE_MIN and j > i and off + j != EOF_OFFSET:
                break
            j += 1
        if off + j == EOF_OFFSET and j < n:
            j = j + 1 if j - i < MAX_CHUNK else j - 1
        out += start.to_bytes(3, 'big') + struct.pack('>H', j - i) + chunk[i:j]
        i = j


def make(a, b):
    if len(b) - 1 > MAX_OFFSET:
        raise SystemExit('MODIFIED is over 16 MiB; IPS offsets cannot reach past that')
    out = bytearray(MAGIC)
    for s, e in diff_ranges(a, b):
        # If any record would start at 0x454F46, start the range one byte
        # earlier (that byte is unchanged, so rewriting it is harmless).
        while True:
            try:
                tmp = bytearray()
                emit(tmp, s, b[s:e])
                out += tmp
                break
            except ValueError:
                s -= 1
    out += EOF
    if len(b) < len(a):
        out += len(b).to_bytes(3, 'big')
    return bytes(out)


def write_new(path, data):
    if os.path.exists(path):
        raise SystemExit(f'{path} exists; pick a new output name')
    with open(path, 'wb') as f:
        f.write(data)


def cmd_make(args):
    a = open(args.original, 'rb').read()
    b = open(args.modified, 'rb').read()
    patch = make(a, b)
    if apply(a, patch) != b:
        raise SystemExit('internal check failed: the patch does not rebuild MODIFIED')
    write_new(args.out, patch)
    recs, _ = parse(patch)
    print(f'{args.out}: {len(patch)} bytes, {len(recs)} records, '
          f'{sum(len(c) for _, c in recs)} bytes written by the patch; checked by applying it')


def cmd_apply(args):
    a = open(args.original, 'rb').read()
    p = open(args.patch, 'rb').read()
    out = apply(a, p)
    write_new(args.out, out)
    changed = sum(1 for x, y in zip(a, out) if x != y) + abs(len(out) - len(a))
    print(f'{args.out}: {len(out)} bytes ({len(a)} before), {changed} bytes changed')


def cmd_info(args):
    p = open(args.patch, 'rb').read()
    recs, trunc = parse(p)
    total = sum(len(c) for _, c in recs)
    print(f'{len(recs)} records, {total} bytes written', end='')
    if recs:
        print(f', lowest 0x{min(o for o, _ in recs):x}, highest end '
              f'0x{max(o + len(c) for o, c in recs):x}', end='')
    print('' if trunc is None else f', truncates to {trunc}')
    if args.records:
        for o, c in recs:
            print(f'  0x{o:06x} +{len(c)}')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('make', help='write an IPS from two files')
    p.add_argument('original'); p.add_argument('modified'); p.add_argument('out')
    p.set_defaults(fn=cmd_make)
    p = sub.add_parser('apply', help='apply an IPS')
    p.add_argument('original'); p.add_argument('patch'); p.add_argument('out')
    p.set_defaults(fn=cmd_apply)
    p = sub.add_parser('info', help='summarise an IPS')
    p.add_argument('patch'); p.add_argument('--records', action='store_true')
    p.set_defaults(fn=cmd_info)
    args = ap.parse_args(argv)
    args.fn(args)


if __name__ == '__main__':
    main()
