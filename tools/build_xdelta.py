#!/usr/bin/env python3
"""Build an xdelta patch for a 3DS game image that works on anyone's decrypt, and prove it.

The problem: the usual way to get a patchable file is to dump the game
encrypted with GodMode9 and decrypt it on the PC (Batch CIA 3DS Decryptor).
The decryptor rebuilds the file with makerom, which writes fresh random bytes
every run: the card seed inside the header of a .cci, the ticket bytes of a
.cia. Two people decrypting the same game get files that differ in those
bytes. A patch encoded against my own decrypt copies them, so it fails for
everyone else with "target window checksum mismatch".

The fix: encode with `-a -A` (no application header, which would otherwise
store my file names) against a copy of the source whose whole header area has
been overwritten with random bytes. xdelta then can't copy anything from that
area and writes it out literally from the target. After encoding, the script
applies the patch three ways, or four with --fresh, and checks each result
against the target's SHA-256:

  1. the real source
  2. a second, independent decrypt of the same game (--fresh), if you have one
  3. the source with only the volatile bytes randomised
  4. the source with the whole header area randomised

Header area, read from the file rather than assumed:
  CCI (NCSD)  0 .. the first partition's offset in the NCSD table. The card
              seed sits at 0x1010, 0x2C bytes.
  CIA         0 .. the content offset (header, certificate chain, ticket, TMD
              and meta, each aligned to 64). The ticket is the volatile part.

    python build_xdelta.py --source SRC.cci --target TGT.cci --out PATCH.xdelta --work TEMPDIR
           [--fresh OTHER_DECRYPT.cci] [--xdelta PATH] [--scan-plain] [--negative-control]

xdelta3 is found from --xdelta, then the XDELTA3 environment variable, then
PATH. The work folder needs free space of about twice the source size (a
scrambled copy and an applied output at a time; both are deleted as it goes).
The player applies the patch with:

    xdelta3 -d -f -s SOURCE PATCH.xdelta OUTPUT

A summary of the run is written next to the patch as <patch>.proof.json.
"""
import argparse
import hashlib
import json
import os
import shutil
import struct
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def find_xdelta(given):
    for c in (given, os.environ.get('XDELTA3'), shutil.which('xdelta3'), shutil.which('xdelta3.exe')):
        if c and os.path.isfile(c):
            return c
    raise SystemExit('xdelta3 not found: pass --xdelta PATH or set XDELTA3')


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 24), b''):
            h.update(b)
    return h.hexdigest()


def run(*args):
    t = time.time()
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit('FAILED rc=%d %s\n%s%s' % (r.returncode, ' '.join(args), r.stdout, r.stderr))
    return time.time() - t, (r.stdout + r.stderr).strip()


def scrambled(src, path, off, n):
    shutil.copyfile(src, path)
    with open(path, 'r+b') as f:
        f.seek(off)
        f.write(os.urandom(n))
    return path


def regions(path):
    """-> (format, header_end, volatile_off, volatile_len)."""
    d = open(path, 'rb').read(0x200)
    if d[0x100:0x104] == b'NCSD':
        parts = [struct.unpack_from('<II', d, 0x120 + 8 * i) for i in range(8)]
        first = min(o * 0x200 for o, n in parts if n)
        return 'CCI', first, 0x1010, 0x2C
    hsz, _, _, csz, tsz, msz = struct.unpack_from('<IHHIII', d, 0)
    if hsz != 0x2020:
        raise SystemExit(path + ': neither an NCSD image (.cci) nor a CIA')
    a64 = lambda x: (x + 63) // 64 * 64  # noqa: E731
    tik = a64(hsz) + a64(csz)
    content = tik + a64(tsz) + a64(msz)
    return 'CIA', content, tik, tsz


def main(argv=None):
    ap = argparse.ArgumentParser(description='Build and prove a header-tolerant xdelta for a 3DS image.')
    ap.add_argument('--source', required=True, help='a decrypted .cci or .cia, as a player would have it')
    ap.add_argument('--target', required=True, help='the file the patch must produce')
    ap.add_argument('--out', required=True, help='patch to write (.xdelta)')
    ap.add_argument('--work', required=True, help='folder for temporary copies')
    ap.add_argument('--fresh', help='a second, independent decrypt of the same game')
    ap.add_argument('--xdelta', help='path to xdelta3')
    ap.add_argument('--skip-encode', action='store_true', help='only run the apply tests on an existing --out')
    ap.add_argument('--scan-plain', action='store_true',
                    help='also encode without secondary compression and scan that for local paths')
    ap.add_argument('--negative-control', action='store_true',
                    help='with --fresh: encode against the untouched source and show it fails on the fresh decrypt')
    a = ap.parse_args(argv)
    xd = find_xdelta(a.xdelta)
    if a.negative_control and not a.fresh:
        raise SystemExit('--negative-control needs --fresh (it shows the patch failing on that decrypt)')
    out = os.path.abspath(a.out)
    if out in (os.path.abspath(a.source), os.path.abspath(a.target)):
        raise SystemExit('--out must not be the source or the target')
    proof = os.path.splitext(a.out)[0] + '.proof.json'
    if not a.skip_encode:
        for p in (a.out, proof):
            if os.path.exists(p):
                raise SystemExit('%s exists; pick a new output name' % p)
    elif not os.path.exists(a.out):
        raise SystemExit('--skip-encode needs an existing --out')
    temps = ['enc_src.bin', 'applied.bin', 'pert.bin', 'plain.xdelta', 'neg.xdelta']
    there = [t for t in temps if os.path.exists(os.path.join(a.work, t))]
    if there:
        raise SystemExit('the work folder already holds %s; use an empty folder' % ', '.join(there))
    os.makedirs(a.work, exist_ok=True)
    res = {}

    fmt, hdr_end, vol_off, vol_len = regions(a.source)
    ssz = os.path.getsize(a.source)
    window = (ssz + (1 << 24) - 1) // (1 << 24) * (1 << 24)   # source size rounded up to 16 MiB
    print('%s source, %d bytes; header area 0..0x%x, volatile 0x%x+0x%x; -B %d' %
          (fmt, ssz, hdr_end, vol_off, vol_len, window), flush=True)
    src_hash, tgt_hash = sha(a.source), sha(a.target)
    print('source sha256', src_hash)
    print('target sha256', tgt_hash, os.path.getsize(a.target), 'bytes', flush=True)
    res.update(format=fmt, source_sha256=src_hash, source_size=ssz, target_sha256=tgt_hash,
               target_size=os.path.getsize(a.target), header_end=hdr_end, B=window)

    if not a.skip_encode:
        enc = scrambled(a.source, os.path.join(a.work, 'enc_src.bin'), 0, hdr_end)
        print('encoding against the header-scrambled source ...', flush=True)
        dt, out = run(xd, '-e', '-f', '-a', '-A', '-9', '-S', 'djw', '-B', str(window), '-s', enc, a.target, a.out)
        os.remove(enc)
        print('encode %.0fs, patch %d bytes %s' % (dt, os.path.getsize(a.out), out), flush=True)
    res['patch_size'] = os.path.getsize(a.out)
    res['patch_sha256'] = sha(a.out)

    head = open(a.out, 'rb').read(8)
    if head[:3] != b'\xd6\xc3\xc4':
        raise SystemExit('output is not a VCDIFF file')
    if head[4] & 0x04:
        raise SystemExit('patch carries an application header (file names); encode with -A')
    print('patch header', head.hex(), '(no application header)', flush=True)

    chk = os.path.join(a.work, 'applied.bin')
    tests = [('real source', a.source, None)]
    if a.fresh:
        tests.append(('fresh independent decrypt', a.fresh, None))
    tests.append(('volatile bytes 0x%x+0x%x randomised' % (vol_off, vol_len), a.source, (vol_off, vol_len)))
    tests.append(('whole header area 0..0x%x randomised' % hdr_end, a.source, (0, hdr_end)))
    res['tests'] = []
    for name, s, scr in tests:
        used = scrambled(s, os.path.join(a.work, 'pert.bin'), *scr) if scr else s
        dt, _ = run(xd, '-d', '-f', '-s', used, a.out, chk)
        got = sha(chk)
        ok = got == tgt_hash
        print('  %-40s %s  %.0fs' % (name, 'OK' if ok else 'MISMATCH ' + got, dt), flush=True)
        res['tests'].append(dict(name=name, ok=ok, sha256=got, seconds=round(dt)))
        if scr:
            os.remove(used)
        os.remove(chk)
        if not ok:
            raise SystemExit(name + ': the applied result differs from the target')

    if a.scan_plain:
        sys.path.insert(0, HERE)
        import scan_paths
        enc = scrambled(a.source, os.path.join(a.work, 'enc_src.bin'), 0, hdr_end)
        plain = os.path.join(a.work, 'plain.xdelta')
        run(xd, '-e', '-f', '-a', '-A', '-9', '-S', 'none', '-B', str(window), '-s', enc, a.target, plain)
        os.remove(enc)
        print('plain copy (no secondary compression), %d bytes:' % os.path.getsize(plain), flush=True)
        res['plain_scan_findings'] = scan_paths.scan(plain, scan_paths.default_needles())
        os.remove(plain)

    if a.negative_control and a.fresh:
        neg = os.path.join(a.work, 'neg.xdelta')
        run(xd, '-e', '-f', '-a', '-A', '-9', '-S', 'djw', '-B', str(window), '-s', a.source, a.target, neg)
        r = subprocess.run([xd, '-d', '-f', '-s', a.fresh, neg, chk], capture_output=True, text=True)
        msg = ' | '.join((r.stdout + r.stderr).strip().splitlines())[-300:]
        print('negative control (encoded against the untouched source) on the fresh decrypt: rc=%d %s'
              % (r.returncode, msg), flush=True)
        res['negative_control_rc'] = r.returncode
        for p in (neg, chk):
            if os.path.exists(p):
                os.remove(p)

    with open(proof, 'w') as f:     # rewritten only on a --skip-encode rerun
        json.dump(res, f, indent=1)
    print('ALL TESTS PASSED', flush=True)


if __name__ == '__main__':
    main()
