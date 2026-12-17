#!/usr/bin/env python3
"""Scan files (an .xdelta, a README, an unzipped release) for strings that give away your machine.

Unzip a zip first: its members are compressed, so a path inside one won't show
up (only the member names and stored members would).

Before publishing a patch I check it for my own folder names, user name and
drive paths, in ASCII and UTF-16LE, case-insensitive. The default list is
generic (Users, AppData, Desktop, Downloads) plus the user name and home folder
of whoever runs the scan, read from the environment. Add your own with
--needle (repeatable): project folder names, a handle, an email.

Drive patterns like "C:\\" are three bytes, so they turn up by chance in tens
of MB of compressed data. Patterns of four bytes or fewer are counted and
shown but not treated as findings. Exit code 1 means at least one longer hit.
Read each hit's context before panicking: a user name that is also an
ordinary English word can turn up in the game's own code and text.

A patch written with secondary compression (xdelta3 -S djw) hides strings, so
scanning it proves little. build_xdelta.py --scan-plain encodes a copy without
secondary compression and scans that instead.

    python scan_paths.py FILE [FILE ...] [--needle TEXT ...]
"""
import argparse
import getpass
import os
import re
import sys

GENERIC = ['Users\\', 'Users/', 'AppData', 'Desktop', 'Downloads', 'Documents\\', 'home/']
CHUNK = 1 << 24


def default_needles():
    out = list(GENERIC)
    try:
        out.append(getpass.getuser())
    except Exception:
        pass
    home = os.path.expanduser('~')
    if home and home != '~':
        out.append(home)
    return [n for n in dict.fromkeys(out) if n]


def scan(path, needles, show=3):
    pats = {}
    for n in needles:
        pats[n] = re.compile(re.escape(n.encode('utf-8')), re.I)
        pats[n + ' (utf16le)'] = re.compile(re.escape(n.encode('utf-16le')), re.I)
    counts = dict.fromkeys(pats, 0)
    ctx = {k: [] for k in pats}
    off, carry = 0, b''
    with open(path, 'rb') as f:
        while True:
            b = f.read(CHUNK)
            if not b:
                break
            data = carry + b
            for k, p in pats.items():
                for m in p.finditer(data):
                    if carry and m.end() <= len(carry):
                        continue        # wholly inside the carried tail: counted last time
                    counts[k] += 1
                    if len(ctx[k]) < show:
                        ctx[k].append((off - len(carry) + m.start(),
                                       data[max(0, m.start() - 24):m.end() + 24]))
            carry = data[-128:]
            off += len(b)
    print(path, off, 'bytes')
    findings = 0
    for k in pats:
        if not counts[k]:
            continue
        short = len(k.replace(' (utf16le)', '')) <= 4
        print('  %-28s %6d  %s' % (k, counts[k], 'count only (short pattern)' if short else 'HIT'))
        if not short:
            findings += counts[k]
        for o, s in ctx[k]:
            print('      @0x%x %r' % (o, s))
    print('  findings:', findings)
    return findings


def main(argv=None):
    ap = argparse.ArgumentParser(description='Scan files for local path and user name strings.')
    ap.add_argument('files', nargs='+')
    ap.add_argument('--needle', action='append', default=[], help='extra text to look for (repeatable)')
    ap.add_argument('--no-defaults', action='store_true', help='only look for the --needle texts')
    a = ap.parse_args(argv)
    needles = ([] if a.no_defaults else default_needles()) + a.needle
    if not needles:
        raise SystemExit('nothing to look for')
    bad = sum(scan(p, needles) for p in a.files)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
