#!/usr/bin/env python3
"""Patch bytes inside a 3DS CRO module and keep its hashes and static.crr valid.

Most of the menu and HUD text in this game is not in archive.fa. It is string
literals inside the four CRO modules in the RomFS (cro/ina_main1.cro,
ina_main2.cro, ina_main3ogre.cro, ina_menu.cro). The loader checks them twice:

  1. The first 0x80 bytes of a CRO are four SHA-256 hashes, of
     [0x80, code offset), [code offset, module name offset),
     [module name offset, data offset) and [data offset, data offset + data size).
     (Header words: code offset 0xB0, data offset 0xB8, data size 0xBC,
     module name offset 0xC0.)
  2. .crr/static.crr lists SHA-256(first 0x80 bytes) of every CRO, sorted.
     The list offset and count are the u32 words at 0x350 and 0x354.

Change one byte of a CRO and both are out of date. The stock system checks
them; some setups (Luma3DS, emulators) may not, so a stale file can seem fine
in testing. Keep both right and the files are valid everywhere. `rehash` does
step 1, `crr` does step 2, `check` proves both.

The update title (v1.4.0) carries its own copies of the CROs and static.crr,
so a patch for the update has to be made against those files too.

Where a string can grow: a literal can use its own bytes plus the zero bytes
after it, up to whichever comes first: the next non-zero byte (usually the next
string), an address the module's own pointers refer to (other data starts
there, even if it is all zeros), a relocation or import patch site (the loader
writes a pointer into that word at load time and overwrites whatever you put
there), or the end of the segment. `room` reports that limit.

A pointer can also lead into the middle of a string, so that "Okinawa" is read
from the tail of "Fukuoka/Okinawa". Changing the bytes from there on changes
that second string too, so `room` warns and `patch` refuses without --force.

Zero bytes are not always free. A few after a string are normal alignment
padding, but a longer run may be other data that happens to be zero (a table,
an empty string, the low bytes of a number), and this tool cannot tell which.
`room` also prints how much fits inside the string's own 4-byte alignment;
stay within that unless you know what the zeros after it are.

If you move a string somewhere else and repoint the code at it, keep the new
address 4-byte aligned: some readers copy strings with aligned vector loads,
which fault on real hardware but not in emulators.

Commands
  info   CRO
  check  CRO [CRO ...] [--crr static.crr]
  rehash CRO OUT
  crr    CRR OUT CRO [CRO ...]       (give every CRO the CRR lists, e.g. all four)
  room   CRO OFFSET                  (OFFSET in file bytes, hex with 0x)
                                     bytes a new string can have there,
                                     its end mark (NUL) included
  patch  CRO OUT --at OFFSET (--text TEXT [--encoding cp932] | --hex HEX)
         [--keep-tail] [--force]     writes the bytes plus a NUL, zeroes the
                                     rest of the old string unless --keep-tail,
                                     rehashes. Refuses to cover a patch site, a
                                     non-zero or pointed-at byte past the old string,
                                     or to change a string a pointer reads from the
                                     middle of the old one; --force does it anyway
                                     and lists it. Never crosses the segment end.
"""
import argparse
import hashlib
import os
import struct
import sys

SEG_NAMES = {0: 'text', 1: 'rodata', 2: 'data', 3: 'bss'}


def u32(d, o):
    return struct.unpack_from('<I', d, o)[0]


def load(path):
    with open(path, 'rb') as f:
        d = f.read()
    if d[0x80:0x84] != b'CRO0':
        raise SystemExit('%s: no CRO0 magic at 0x80' % path)
    if not complete(d):
        raise SystemExit('%s: truncated or damaged CRO (a header points past the end of the file)' % path)
    return d


def complete(d):
    """True if everything the header points to is inside the file."""
    if len(d) < 0x138 or len(d) < u32(d, 0x90):
        return False
    ends = [u32(d, 0xB8) + u32(d, 0xBC), u32(d, 0xC0) + u32(d, 0xC4)]
    ends += [u32(d, hdr) + 12 * u32(d, hdr + 4) for hdr in (0xC8, 0xF8, 0x128)]
    if max(ends) > len(d):
        return False
    return all(so + sz <= len(d) for so, sz, ty in segments(d) if ty != 3)


def regions(d):
    code, data, dsize, name = u32(d, 0xB0), u32(d, 0xB8), u32(d, 0xBC), u32(d, 0xC0)
    return [(0x80, code), (code, name), (name, data), (data, data + dsize)]


def hashes(d):
    return [hashlib.sha256(bytes(d[a:z])).digest() for a, z in regions(d)]


def hashes_ok(d):
    return all(d[32 * i:32 * i + 32] == h for i, h in enumerate(hashes(d)))


def rehash(d):
    b = bytearray(d)
    for i, h in enumerate(hashes(b)):
        b[32 * i:32 * i + 32] = h
    return bytes(b)


def segments(d):
    off, n = u32(d, 0xC8), u32(d, 0xCC)
    return [struct.unpack_from('<3I', d, off + 12 * k) for k in range(n)]


def patch_sites(d):
    """File offsets the loader writes to: internal relocations (table at 0x128) and import patches (0xF8)."""
    segs = segments(d)
    sites = []
    for hdr in (0x128, 0xF8):
        off, n = u32(d, hdr), u32(d, hdr + 4)
        for k in range(n):
            t = u32(d, off + 12 * k)
            if (t & 0xF) < len(segs):
                sites.append(segs[t & 0xF][0] + (t >> 4))
    return sorted(set(sites))


def pointed_at(d):
    """File offsets the internal relocations point to: each is the start of some data."""
    segs = segments(d)
    off, n = u32(d, 0x128), u32(d, 0x12C)
    out = set()
    for k in range(n):
        seg, addend = d[off + 12 * k + 5], u32(d, off + 12 * k + 8)
        if seg < len(segs) and segs[seg][2] != 3:
            out.add(segs[seg][0] + addend)
    return sorted(out)


def crr_table(crr):
    if crr[:4] != b'CRR0':
        raise SystemExit('no CRR0 magic')
    return u32(crr, 0x350), u32(crr, 0x354)


def segment_of(d, off):
    for k, (so, sz, ty) in enumerate(segments(d)):
        # bss (type 3) is memory only: its file offset is 0, over the header.
        if ty != 3 and so <= off < so + sz:
            return k, so, sz, ty
    return None


def string_end(d, off, seg_end):
    """Offset of the NUL that ends the string at off (seg_end if there is none)."""
    end = d.find(b'\0', off, seg_end)
    return seg_end if end < 0 else end


def room(d, off):
    seg = segment_of(d, off)
    if seg is None:
        raise SystemExit('0x%x is not inside any segment' % off)
    _k, so, sz, _ty = seg
    sites = patch_sites(d)
    after = [s for s in sites if s >= off]
    limit = min([so + sz] + after[:1])
    # A site is a 4-byte word: an offset anywhere inside one is overwritten too.
    on_site = any(s <= off < s + 4 for s in sites)
    if on_site:
        limit = off
    # After the string only zero bytes are free: stop at the next non-zero one,
    # or earlier if a pointer says other data starts inside the zeros.
    end = min(string_end(d, off, so + sz), limit)
    limit = min([limit] + [t for t in pointed_at(d) if t > end][:1])
    limit = end + len(d[end:limit]) - len(d[end:limit].lstrip(b'\0'))
    return seg, limit, on_site


def inside_pointers(d, off, end):
    """Pointers into the middle of the string [off, end], its end mark included."""
    return [t for t in pointed_at(d) if off < t <= end]


def outer_warning(d, off, seg_start, seg_end):
    """Warning text if off is in the middle of a longer string, else None."""
    start = d.rfind(b'\0', seg_start, off) + 1 or seg_start
    if start >= off:
        return None
    return ('WARNING: 0x%x is in the middle of a longer string that starts at or after 0x%x (%r); '
            'changing it changes that one too' % (off, start, bytes(d[start:string_end(d, off, seg_end)])))


def shared_changes(d, after, off, old_end):
    """Which of those would read something else once d has become after."""
    return ['the string a pointer reads from 0x%x: %r' % (t, bytes(d[t:old_end]))
            for t in inside_pointers(d, off, old_end) if after[t:old_end + 1] != d[t:old_end + 1]]


def number(text, what):
    try:
        return int(text, 0)
    except ValueError:
        raise SystemExit('%s: %r is not a number (use hex with 0x)' % (what, text))


def covered(d, off, stop, old_end):
    """What writing [off, stop) would destroy: patch sites and non-zero bytes past the old string."""
    found = ['patch site word at 0x%x (the loader overwrites it)' % s
             for s in patch_sites(d) if s < stop and s + 4 > off]
    found += ['data at 0x%x that a pointer refers to' % t for t in pointed_at(d) if old_end < t < stop]
    i = old_end
    while i < stop:
        if d[i]:
            j = i
            while j < stop and d[j]:
                j += 1
            found.append('%d non-zero bytes at 0x%x: %r' % (j - i, i, bytes(d[i:j])))
            i = j
        i += 1
    return found


# ---------------------------------------------------------------- commands

def cmd_info(a):
    d = load(a.cro)
    name_off, name_len = u32(d, 0xC0), u32(d, 0xC4)
    print('module  %s' % d[name_off:name_off + name_len].rstrip(b'\0').decode('ascii', 'replace'))
    print('size    %d (header says %d)' % (len(d), u32(d, 0x90)))
    for k, (so, sz, ty) in enumerate(segments(d)):
        print('segment %d %-6s 0x%08x size 0x%x' % (k, SEG_NAMES.get(ty, ty), so, sz))
    print('patch sites %d' % len(patch_sites(d)))
    print('header hashes %s' % ('OK' if hashes_ok(d) else 'STALE (run rehash)'))
    print('crr hash %s' % hashlib.sha256(d[:0x80]).hexdigest())


def cmd_check(a):
    bad = 0
    ds = []
    for p in a.cro:
        d = load(p)
        ds.append(d)
        ok = hashes_ok(d)
        bad += not ok
        print('%-40s header hashes %s' % (os.path.basename(p), 'OK' if ok else 'STALE'))
    if a.crr:
        crr = open(a.crr, 'rb').read()
        off, n = crr_table(crr)
        listed = [crr[off + 32 * i:off + 32 * i + 32] for i in range(n)]
        if listed != sorted(listed):
            print('static.crr hash list is not sorted')
            bad += 1
        for p, d in zip(a.cro, ds):
            ok = hashlib.sha256(d[:0x80]).digest() in listed
            bad += not ok
            print('%-40s listed in static.crr %s' % (os.path.basename(p), 'yes' if ok else 'NO'))
    print('PASS' if not bad else 'FAIL')
    return 1 if bad else 0


def write_new(path, data):
    if os.path.exists(path):
        raise SystemExit('%s exists; pick a new output path' % path)
    with open(path, 'wb') as f:
        f.write(data)


def cmd_rehash(a):
    d = load(a.cro)
    write_new(a.out, rehash(d))
    print('%s: hashes %s' % (a.out, 'were already right' if hashes_ok(d) else 'rewritten'))


def cmd_crr(a):
    crr = bytearray(open(a.crr, 'rb').read())
    off, n = crr_table(crr)
    if len(a.cro) != n:
        raise SystemExit('static.crr lists %d modules; give all %d CROs (got %d)' % (n, n, len(a.cro)))
    ds = [load(p) for p in a.cro]
    stale = [p for p, d in zip(a.cro, ds) if not hashes_ok(d)]
    if stale:
        raise SystemExit('rehash these first: %s' % ', '.join(stale))
    crr[off:off + 32 * n] = b''.join(sorted(hashlib.sha256(d[:0x80]).digest() for d in ds))
    write_new(a.out, bytes(crr))
    print('%s: %d hashes written at 0x%x' % (a.out, n, off))


def cmd_room(a):
    d = load(a.cro)
    off = number(a.offset, 'OFFSET')
    (k, so, sz, ty), limit, on_site = room(d, off)
    end = string_end(d, off, so + sz)
    print('segment %d (%s 0x%x..0x%x)' % (k, SEG_NAMES.get(ty, ty), so, so + sz))
    print('current bytes %d (to the first NUL): %s' % (end - off, d[off:end].hex()))
    print('room: a new string can have %d bytes including its end mark (0x%x..0x%x)' % (limit - off, off, limit))
    aligned = (end + 4) & ~3
    if limit > aligned:
        print('note: only %d of those are certainly string plus alignment padding; the zeros after that '
              'may belong to other data' % (aligned - off))
    outer = outer_warning(d, off, so, so + sz)
    if outer:
        print(outer)
    for t in inside_pointers(d, off, end):
        print('WARNING: a pointer reads %r from 0x%x inside this string; keep the bytes from there on '
              'as they are, or patch needs --force' % (bytes(d[t:end]), t))
    if on_site:
        print('WARNING: 0x%x is inside a patch site word; the loader overwrites it' % off)


def cmd_patch(a):
    d = bytearray(load(a.cro))
    off = number(a.at, '--at')
    try:
        new = bytes.fromhex(a.hex) if a.hex is not None else a.text.encode(a.encoding)
    except (ValueError, LookupError) as e:
        raise SystemExit('%s: %s' % ('--hex' if a.hex is not None else '--text', e))
    (_k, so, sz, _ty), limit, on_site = room(d, off)
    need = len(new) + 1
    if off + need > so + sz:
        raise SystemExit('%d bytes + NUL run past the end of the segment at 0x%x' % (len(new), so + sz))
    old_end = string_end(d, off, so + sz)
    after = bytearray(d)
    after[off:off + need] = new + b'\0'
    tail_end = min([old_end] + [s for s in patch_sites(d) if s >= off][:1])
    if not a.keep_tail and tail_end > off + len(new):
        after[off + len(new):tail_end] = bytes(tail_end - off - len(new))
    over = covered(d, off, off + need, old_end)
    shared = shared_changes(d, after, off, old_end)
    lost = over + shared
    if lost and not a.force:
        if on_site:
            what = '0x%x is inside a patch site word' % off
        elif over:
            what = '%d bytes + NUL do not fit: room is %d bytes' % (len(new), limit - off)
        else:
            what = 'a pointer reads from the middle of this string'
        raise SystemExit('%s\nwould overwrite %s\nnothing written (--force to do it anyway)'
                         % (what, '\nwould overwrite '.join(lost)))
    outer = outer_warning(d, off, so, so + sz)
    if outer:
        print(outer)
    d = after
    write_new(a.out, rehash(bytes(d)))
    for line in lost:
        print('--force: overwrote %s' % line)
    print('%s: %d bytes at 0x%x, rehashed; now run crr' % (a.out, len(new), off))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('info'); p.add_argument('cro')
    p = sub.add_parser('check'); p.add_argument('cro', nargs='+'); p.add_argument('--crr')
    p = sub.add_parser('rehash'); p.add_argument('cro'); p.add_argument('out')
    p = sub.add_parser('crr'); p.add_argument('crr'); p.add_argument('out'); p.add_argument('cro', nargs='+')
    p = sub.add_parser('room', description='Bytes a new string can have at OFFSET, end mark included. '
                       'Zero bytes past 4-byte alignment may belong to other data, so be careful with them.')
    p.add_argument('cro'); p.add_argument('offset')
    p = sub.add_parser('patch')
    p.add_argument('cro'); p.add_argument('out'); p.add_argument('--at', required=True)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--text'); g.add_argument('--hex')
    p.add_argument('--encoding', default='cp932')
    p.add_argument('--keep-tail', action='store_true')
    p.add_argument('--force', action='store_true',
                   help='overwrite patch sites, other data or a shared string end, and say which')
    a = ap.parse_args()
    rc = {'info': cmd_info, 'check': cmd_check, 'rehash': cmd_rehash, 'crr': cmd_crr,
          'room': cmd_room, 'patch': cmd_patch}[a.cmd](a)
    sys.exit(rc or 0)


if __name__ == '__main__':
    main()
