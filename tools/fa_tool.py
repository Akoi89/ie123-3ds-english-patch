#!/usr/bin/env python3
"""Read and rewrite archive.fa, the single big container in the RomFS of
Inazuma Eleven 1, 2, 3!! Endou Mamoru Densetsu (3DS).

The container has the magic B123. It is a Level-5 ARC0/XFSA variant with
uncompressed tables and 24-byte directory entries. The layout was first worked
out by the Spanish translation project (luishidalgoa/inazuma-eleven-123-spanish,
docs/FORMATOS.md); this is a separate, standalone implementation.

  header (0x48 bytes)
    0x00  'B123'
    0x04  u32  directory entries offset (24 bytes each)
    0x08  u32  directory hash table offset (u32 each)
    0x0C  u32  file entries offset (16 bytes each)
    0x10  u32  name table offset
    0x14  u32  data offset (file entry offsets are relative to this)
    0x18  u16  directory count       0x1A u16 directory hash count
    0x1C  u32  file entry count
  directory entry: crc32, u16 file count, u16 subdir count, u32 name base,
                   u32 first file index, u32 first subdir index, u32 dir name offset
  file entry:      crc32 of the name, u32 name offset (relative to the dir's
                   name base), u32 data offset, u32 size

Retail layout, measured on the Japanese 2.5.0 archive: every member body
starts at the next 4-byte boundary after the previous body plus at least one
zero byte, i.e. next = (end + 4) & ~3, and the file ends the same way.
`rebuild` writes that layout, so rebuilding an untouched retail archive gives
the same bytes.

Commands
  list     ARCHIVE [--filter GLOB] [--method]
  extract  ARCHIVE OUTDIR [--filter GLOB] [--decompress]
  replace  ARCHIVE OUT  (--member PATH=FILE ... | --from-dir DIR)
           Copies ARCHIVE to OUT, then writes each new member in its old slot
           when it fits (zero-filled up to the old body's size) or appends it at the end,
           16-aligned, and zeroes the old body. Fast; the file only grows.
  rebuild  ARCHIVE OUT  [--member PATH=FILE ...] [--from-dir DIR]
           Writes a compact archive: tables copied with new offsets and sizes,
           bodies in their original order, retail spacing. Removes the dead
           space that `replace` leaves behind.
  compare  A B
           Member by member comparison (names, sizes, SHA-256 of contents).

--from-dir DIR takes every file under DIR whose relative path (with forward
slashes) names a member, for example DIR/inazuma1/data_iz/logic/item.STR.
New members cannot be added and members cannot be removed; only contents
change.

Decompression (`extract --decompress`) handles the Level-5 member header
(low 3 bits method, high 29 bits size): 0 none, 1 LZ10, 4 RLE, 5 zlib.
Huffman members (2, 3) are written as stored and listed on stderr.
There is no compressor here. `replace` and `rebuild` write replacement bodies
exactly as given, so give them in the same form the original member had.
"""
import argparse
import fnmatch
import hashlib
import os
import shutil
import struct
import sys
import zlib

CHUNK = 1 << 23


class FaArchive:
    """Index of a B123 archive. Reads the tables only; bodies are read on demand."""

    def __init__(self, path):
        self.path = path
        with open(path, 'rb') as f:
            head = f.read(0x48)
            if head[:4] != b'B123':
                raise SystemExit('%s: magic %r, expected B123' % (path, head[:4]))
            (self.de_off, self.dh_off, self.fe_off, self.name_off,
             self.data_off) = struct.unpack_from('<5I', head, 4)
            self.de_cnt, self.dh_cnt = struct.unpack_from('<HH', head, 0x18)
            self.fe_cnt = struct.unpack_from('<I', head, 0x1C)[0]
            f.seek(0)
            self.tables = f.read(self.data_off)
            f.seek(0, 2)
            self.size = f.tell()
        # members: list of [path, file_entry_index, offset_rel, size] in table order
        self.members = []
        t = self.tables
        for i in range(self.de_cnt):
            o = self.de_off + 24 * i
            nfiles = struct.unpack_from('<H', t, o + 4)[0]
            name_base, first = struct.unpack_from('<II', t, o + 8)
            dir_name = self._name(struct.unpack_from('<I', t, o + 20)[0])
            for j in range(nfiles):
                k = first + j
                _crc, nrel, off, size = struct.unpack_from('<4I', t, self.fe_off + 16 * k)
                self.members.append((dir_name + self._name(name_base + nrel), k, off, size))
        self.by_path = {m[0]: m for m in self.members}
        if len(self.by_path) != len(self.members):
            raise SystemExit('%s: duplicate member paths' % path)

    def _name(self, rel):
        o = self.name_off + rel
        return self.tables[o:self.tables.index(b'\0', o)].decode('shift-jis', 'replace')

    def read(self, path, f=None):
        _p, _k, off, size = self.by_path[path]
        own = f is None
        if own:
            f = open(self.path, 'rb')
        try:
            f.seek(self.data_off + off)
            b = f.read(size)
        finally:
            if own:
                f.close()
        if len(b) != size:
            raise SystemExit('%s: member %s runs past the end of the file' % (self.path, path))
        return b

    def select(self, pattern):
        if not pattern:
            return list(self.members)
        return [m for m in self.members if fnmatch.fnmatchcase(m[0], pattern)]


# ---------------------------------------------------------------- Level-5 member compression

def l5_header(b):
    if len(b) < 4:
        return None, 0
    v = struct.unpack_from('<I', b, 0)[0]
    return v & 7, v >> 3


def plausible(b):
    """True when the first word looks like a Level-5 compression header for this body."""
    method, size = l5_header(b)
    if method is None or method > 5:
        return False
    if method == 0:
        return size == len(b) - 4
    return len(b) <= size <= len(b) * 400 and size <= 96 << 20


def _lz10(b, size):
    out = bytearray()
    p = 4
    while len(out) < size and p < len(b):
        flags = b[p]
        p += 1
        for bit in range(8):
            if len(out) >= size or p >= len(b):
                break
            if flags & (0x80 >> bit):
                v = (b[p] << 8) | b[p + 1]
                p += 2
                dist = (v & 0xFFF) + 1
                for _ in range((v >> 12) + 3):
                    out.append(out[-dist])
            else:
                out.append(b[p])
                p += 1
    return bytes(out[:size])


def _rle(b, size):
    out = bytearray()
    p = 4
    while len(out) < size and p < len(b):
        flag = b[p]
        p += 1
        if flag & 0x80:
            out += bytes([b[p]]) * ((flag & 0x7F) + 3)
            p += 1
        else:
            n = (flag & 0x7F) + 1
            out += b[p:p + n]
            p += n
    return bytes(out[:size])


def decompress(b):
    """-> (data, label). Bodies that do not look compressed come back unchanged."""
    if not plausible(b):
        return b, 'stored'
    method, size = l5_header(b)
    if method == 0:
        return b[4:4 + size], 'none'
    if method == 1:
        return _lz10(b, size), 'lz10'
    if method == 4:
        return _rle(b, size), 'rle'
    if method == 5:
        return zlib.decompress(b[4:])[:size], 'zlib'
    return b, 'huffman (left as stored)'


def method_label(b):
    if not plausible(b):
        return 'stored'
    return {0: 'none', 1: 'lz10', 2: 'huff4', 3: 'huff8', 4: 'rle', 5: 'zlib'}[l5_header(b)[0]]


# ---------------------------------------------------------------- helpers

def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def load_replacements(arc, pairs, from_dir):
    rep = {}
    for item in pairs or []:
        if '=' not in item:
            raise SystemExit('--member wants PATH=FILE, got %r' % item)
        path, src = item.split('=', 1)
        rep[path] = src
    if from_dir:
        for root, _dirs, files in os.walk(from_dir):
            for n in files:
                full = os.path.join(root, n)
                rel = os.path.relpath(full, from_dir).replace(os.sep, '/')
                if rel in arc.by_path:
                    rep[rel] = full
                else:
                    print('skipped (not a member): %s' % rel, file=sys.stderr)
    missing = [p for p in rep if p not in arc.by_path]
    if missing:
        raise SystemExit('not members of the archive: %s' % ', '.join(missing[:10]))
    out = {}
    for path, src in rep.items():
        with open(src, 'rb') as f:
            out[path] = f.read()
    return out


def refuse_overwrite(src, dst):
    if os.path.exists(dst):
        raise SystemExit('%s exists; pick a new output path' % dst)
    if os.path.abspath(src) == os.path.abspath(dst):
        raise SystemExit('output must differ from the input')


def set_entry(buf, fe_off, k, off, size):
    struct.pack_into('<II', buf, fe_off + 16 * k + 8, off, size)


# ---------------------------------------------------------------- commands

def cmd_list(a):
    arc = FaArchive(a.archive)
    with open(arc.path, 'rb') as f:
        for path, _k, off, size in arc.select(a.filter):
            if a.method:
                f.seek(arc.data_off + off)
                print('%-12d %-10d %-8s %s' % (arc.data_off + off, size, method_label(f.read(min(size, 16))), path))
            else:
                print('%-12d %-10d %s' % (arc.data_off + off, size, path))
    print('%d members, data at 0x%x, file %d bytes' % (len(arc.members), arc.data_off, arc.size), file=sys.stderr)


def cmd_extract(a):
    arc = FaArchive(a.archive)
    sel = arc.select(a.filter)
    left = []
    dsts = [os.path.join(a.outdir, *path.split('/')) for path, _k, _o, _s in sel]
    there = [d for d in dsts if os.path.exists(d)]
    if there:
        raise SystemExit('%d output file(s) already exist, e.g. %s; extract into an empty folder'
                         % (len(there), there[0]))
    with open(arc.path, 'rb') as f:
        for (path, _k, _off, _size), dst in zip(sel, dsts):
            b = arc.read(path, f)
            if a.decompress:
                b, how = decompress(b)
                if how.startswith('huffman'):
                    left.append(path)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, 'xb') as o:
                o.write(b)
    print('extracted %d members to %s' % (len(sel), a.outdir), file=sys.stderr)
    for p in left:
        print('left compressed (Huffman): %s' % p, file=sys.stderr)


def cmd_replace(a):
    arc = FaArchive(a.archive)
    rep = load_replacements(arc, a.member, a.from_dir)
    if not rep:
        raise SystemExit('nothing to replace')
    refuse_overwrite(a.archive, a.out)
    starts = sorted(set(m[2] for m in arc.members))
    data_end = arc.size - arc.data_off
    shutil.copyfile(a.archive, a.out)
    tables = bytearray(arc.tables)
    with open(a.out, 'r+b') as f:
        for path, new in sorted(rep.items()):
            _p, k, off, size = arc.by_path[path]
            i = starts.index(off)
            slot = (starts[i + 1] if i + 1 < len(starts) else data_end) - off
            if len(new) <= slot:
                f.seek(arc.data_off + off)
                f.write(new + bytes(size - len(new) if size > len(new) else 0))
                set_entry(tables, arc.fe_off, k, off, len(new))
                how = 'in place'
            else:
                f.seek(arc.data_off + off)
                f.write(bytes(size))
                f.seek(0, 2)
                f.write(bytes(-f.tell() % 16))
                new_off = f.tell() - arc.data_off
                f.write(new)
                set_entry(tables, arc.fe_off, k, new_off, len(new))
                how = 'appended'
            print('%-8s %-10d -> %-10d %s' % (how, size, len(new), path))
        f.seek(0)
        f.write(tables)
    print('wrote %s (%d bytes)' % (a.out, os.path.getsize(a.out)), file=sys.stderr)


def cmd_rebuild(a):
    arc = FaArchive(a.archive)
    rep = load_replacements(arc, a.member, a.from_dir)
    refuse_overwrite(a.archive, a.out)
    order = sorted(arc.members, key=lambda m: m[2])  # original body order
    tables = bytearray(arc.tables)
    pos = 0
    with open(arc.path, 'rb') as f, open(a.out, 'wb') as o:
        o.write(tables)  # placeholder, rewritten at the end
        for n, (path, k, _off, _size) in enumerate(order):
            body = rep[path] if path in rep else arc.read(path, f)
            if n:
                nxt = (pos + 4) & ~3
                o.write(bytes(nxt - pos))
                pos = nxt
            o.write(body)
            set_entry(tables, arc.fe_off, k, pos, len(body))
            pos += len(body)
        o.write(bytes(((pos + 4) & ~3) - pos))
        o.seek(0)
        o.write(tables)
    print('wrote %s (%d bytes, %d members, %d replaced)' % (a.out, os.path.getsize(a.out), len(order), len(rep)),
          file=sys.stderr)


def cmd_compare(a):
    x, y = FaArchive(a.a), FaArchive(a.b)
    only_x = sorted(set(x.by_path) - set(y.by_path))
    only_y = sorted(set(y.by_path) - set(x.by_path))
    diff = []
    with open(x.path, 'rb') as fx, open(y.path, 'rb') as fy:
        for path in sorted(set(x.by_path) & set(y.by_path)):
            if x.by_path[path][3] != y.by_path[path][3] or x.read(path, fx) != y.read(path, fy):
                diff.append(path)
    for p in only_x:
        print('only in A: %s' % p)
    for p in only_y:
        print('only in B: %s' % p)
    for p in diff:
        print('differs:   %s' % p)
    same = len(set(x.by_path) & set(y.by_path)) - len(diff)
    print('%d members identical, %d differ, %d only in A, %d only in B' % (same, len(diff), len(only_x), len(only_y)))
    return 1 if (diff or only_x or only_y) else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('list')
    p.add_argument('archive')
    p.add_argument('--filter', help='fnmatch pattern on the member path, e.g. "inazuma1/*.STR"')
    p.add_argument('--method', action='store_true', help='also show the compression method of each body')
    p = sub.add_parser('extract')
    p.add_argument('archive')
    p.add_argument('outdir')
    p.add_argument('--filter')
    p.add_argument('--decompress', action='store_true')
    for name in ('replace', 'rebuild'):
        p = sub.add_parser(name)
        p.add_argument('archive')
        p.add_argument('out')
        p.add_argument('--member', action='append', metavar='PATH=FILE')
        p.add_argument('--from-dir', metavar='DIR')
    p = sub.add_parser('compare')
    p.add_argument('a')
    p.add_argument('b')
    a = ap.parse_args()
    rc = {'list': cmd_list, 'extract': cmd_extract, 'replace': cmd_replace,
          'rebuild': cmd_rebuild, 'compare': cmd_compare}[a.cmd](a)
    sys.exit(rc or 0)


if __name__ == '__main__':
    main()
