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

Where a string can grow: a literal can only use the bytes up to the next
relocation or import patch site, because the loader writes a pointer into
that word at load time and overwrites whatever you put there. `room` reports
that limit. If you move a string somewhere else and repoint the code at it,
keep the new address 4-byte aligned: some readers copy strings with aligned
vector loads, which fault on real hardware but not in emulators.

Commands
  info   CRO
  check  CRO [CRO ...] [--crr static.crr]
  rehash CRO OUT
  crr    CRR OUT CRO [CRO ...]       (give every CRO the CRR lists, e.g. all four)
  room   CRO OFFSET                  (OFFSET in file bytes, hex with 0x)
  patch  CRO OUT --at OFFSET (--text TEXT [--encoding cp932] | --hex HEX)
         [--keep-tail]               writes the bytes plus a NUL, zeroes the
                                     rest of the old string unless --keep-tail,
                                     refuses to cross a patch site, rehashes.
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
    return d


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


def crr_table(crr):
    if crr[:4] != b'CRR0':
        raise SystemExit('no CRR0 magic')
    return u32(crr, 0x350), u32(crr, 0x354)


def segment_of(d, off):
    for k, (so, sz, ty) in enumerate(segments(d)):
        if so <= off < so + sz:
            return k, so, sz, ty
    return None


def room(d, off):
    seg = segment_of(d, off)
    if seg is None:
        raise SystemExit('0x%x is not inside any segment' % off)
    _k, so, sz, _ty = seg
    sites = patch_sites(d)
    after = [s for s in sites if s >= off]
    limit = min([so + sz] + after[:1])
    # A site is a 4-byte word: an offset anywhere inside one is overwritten too.
    return seg, limit, any(s <= off < s + 4 for s in sites)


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
    off = int(a.offset, 0)
    (k, so, sz, ty), limit, on_site = room(d, off)
    end = d.index(b'\0', off)
    print('segment %d (%s 0x%x..0x%x)' % (k, SEG_NAMES.get(ty, ty), so, so + sz))
    print('current bytes %d (to the first NUL): %s' % (end - off, d[off:end].hex()))
    print('room to the next patch site or segment end: %d bytes (0x%x..0x%x)' % (limit - off, off, limit))
    if on_site:
        print('WARNING: 0x%x is inside a patch site word; the loader overwrites it' % off)


def cmd_patch(a):
    d = bytearray(load(a.cro))
    off = int(a.at, 0)
    new = bytes.fromhex(a.hex) if a.hex is not None else a.text.encode(a.encoding)
    _seg, limit, on_site = room(d, off)
    if on_site:
        raise SystemExit('0x%x is inside a patch site word' % off)
    need = len(new) + 1
    if off + need > limit:
        raise SystemExit('%d bytes + NUL do not fit: room is %d bytes' % (len(new), limit - off))
    old_end = d.index(b'\0', off)
    d[off:off + len(new)] = new
    d[off + len(new)] = 0
    if not a.keep_tail and old_end > off + len(new):
        d[off + len(new):min(old_end, limit)] = bytes(min(old_end, limit) - off - len(new))
    write_new(a.out, rehash(bytes(d)))
    print('%s: %d bytes at 0x%x, rehashed; now run crr' % (a.out, len(new), off))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('info'); p.add_argument('cro')
    p = sub.add_parser('check'); p.add_argument('cro', nargs='+'); p.add_argument('--crr')
    p = sub.add_parser('rehash'); p.add_argument('cro'); p.add_argument('out')
    p = sub.add_parser('crr'); p.add_argument('crr'); p.add_argument('out'); p.add_argument('cro', nargs='+')
    p = sub.add_parser('room'); p.add_argument('cro'); p.add_argument('offset')
    p = sub.add_parser('patch')
    p.add_argument('cro'); p.add_argument('out'); p.add_argument('--at', required=True)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--text'); g.add_argument('--hex')
    p.add_argument('--encoding', default='cp932')
    p.add_argument('--keep-tail', action='store_true')
    a = ap.parse_args()
    rc = {'info': cmd_info, 'check': cmd_check, 'rehash': cmd_rehash, 'crr': cmd_crr,
          'room': cmd_room, 'patch': cmd_patch}[a.cmd](a)
    sys.exit(rc or 0)


if __name__ == '__main__':
    main()
