#!/usr/bin/env python3
"""Export and re-import the text in the game's .STR string pools.

The .STR files under */data_iz/logic/ (item, unitbase, command, games,
rpgtitle, tacticscmd ...) hold the names and short texts that the .dat tables
point at. Two layouts turn up:

  slot    the file is a run of 32-byte slots. A string starts at a slot
          boundary and ends with a NUL; a long one runs on into the following
          slots. The tables refer to a string by its slot number, so a string
          cannot move. Slot 0 is often a string too (command.STR, rpgtitle.STR).
  packed  strings sit back to back, each ended by a NUL, and the file size is
          not a multiple of 32 (sp_binder.STR in the 3 Ogre data).

The tool decides which by looking at the file and says so in the export.

    python str_tool.py export FILE.STR OUT.txt [--encoding cp932]
    python str_tool.py import FILE.STR IN.txt OUT.STR [--spill]

The text file has one line per string: its byte offset in hex, a tab, then the
text. Edit the text, keep the offset. Bytes that are not plain printable
Shift-JIS are written as {XX} (two hex digits), and so is a literal { or }, so
an export followed by an import gives back the same file byte for byte.

Import writes each string back in place, so it has to fit. By default the room
is what the old string already had: for a slot file, the slots it filled
(a 5 byte string in one slot has 31 bytes of room); for a packed file, its old
length. --spill also lets a string run on into the following empty slots up to
the next string. Only use it if you know nothing points at those slots: an all
zero slot can be an empty string that a table entry still uses.

Lessons from my patch, worth knowing before you put English in here:
  * Some screens (item and profile panels) do not draw half-width ASCII from
    these pools. I had to use full-width letters or the font's two-letter
    codes there.
  * The game's own text uses Shift-JIS; anything outside it has to be mapped
    onto codes the font actually has.
"""
import argparse
import os
import re
import sys

SLOT = 32
ESC = re.compile(r'\{([0-9A-Fa-f]{2})\}')


def entries(d):
    """-> list of (offset, raw bytes) for every non-empty NUL-terminated run."""
    out, i, n = [], 0, len(d)
    while i < n:
        if d[i] == 0:
            i += 1
            continue
        j = d.find(b'\0', i)
        if j < 0:
            j = n
        out.append((i, d[i:j]))
        i = j + 1
    return out


def layout(d, ents):
    if len(d) % SLOT == 0 and all(o % SLOT == 0 for o, _ in ents):
        return 'slot'
    return 'packed'


def decode(raw, enc):
    """Bytes -> text with {XX} escapes; escaped so that encode() returns the same bytes."""
    out, i, n = [], 0, len(raw)
    while i < n:
        b = raw[i]
        for size in (2, 1) if (0x81 <= b <= 0x9F or 0xE0 <= b <= 0xFC) and i + 1 < n else (1,):
            chunk = raw[i:i + size]
            try:
                ch = chunk.decode(enc)
            except UnicodeDecodeError:
                continue
            if (len(ch) == 1 and (ch.isprintable() or ch == '\u3000') and ch not in '{}'
                    and ch.encode(enc) == chunk):
                out.append(ch)
                i += size
                break
        else:
            out.append('{%02X}' % b)
            i += 1
    return ''.join(out)


def encode(text, enc):
    out, pos = bytearray(), 0
    for m in ESC.finditer(text):
        out += text[pos:m.start()].encode(enc)
        out.append(int(m.group(1), 16))
        pos = m.end()
    out += text[pos:].encode(enc)
    return bytes(out)


def cmd_export(a):
    d = open(a.file, 'rb').read()
    ents = entries(d)
    kind = layout(d, ents)
    if os.path.exists(a.out):
        raise SystemExit(a.out + ' exists; pick a new output name')
    with open(a.out, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# str_tool export: layout %s, %d bytes, %d strings, encoding %s\n'
                % (kind, len(d), len(ents), a.encoding))
        for o, raw in ents:
            f.write('%06x\t%s\n' % (o, decode(raw, a.encoding)))
    print('%s: %s layout, %d strings -> %s' % (a.file, kind, len(ents), a.out))


def read_txt(path):
    rows = []
    with open(path, encoding='utf-8-sig') as f:     # tolerate a BOM from Windows editors
        for ln, line in enumerate(f, 1):
            line = line.rstrip('\n').rstrip('\r')
            if not line or line.startswith('#'):
                continue
            off, sep, text = line.partition('\t')
            if not sep:
                raise SystemExit('%s line %d: no tab after the offset' % (path, ln))
            rows.append((ln, int(off, 16), text))
    return rows


def cmd_import(a):
    d = open(a.file, 'rb').read()
    ents = entries(d)
    kind = layout(d, ents)
    old = dict(ents)
    starts = sorted(old)
    nxt = {o: (starts[k + 1] if k + 1 < len(starts) else len(d)) for k, o in enumerate(starts)}
    out = bytearray(d)
    bad, changed = [], 0
    for ln, off, text in read_txt(a.txt):
        if off not in old:
            bad.append('line %d: 0x%x is not the start of a string in %s' % (ln, off, a.file))
            continue
        new = encode(text, a.encoding)
        if b'\0' in new:
            bad.append('line %d: text contains a NUL byte' % ln)
            continue
        if kind == 'slot':
            used = (len(old[off]) + 1 + SLOT - 1) // SLOT * SLOT
            room = (nxt[off] - off if a.spill else used) - 1
        else:
            room = len(old[off])
        if len(new) > room:
            bad.append('line %d (0x%x): %d bytes, room %d' % (ln, off, len(new), room))
            continue
        if new != old[off]:
            changed += 1
        end = off + max(len(old[off]), len(new)) + 1
        out[off:end] = new + b'\0' * (end - off - len(new))
    if bad:
        print('\n'.join(bad), file=sys.stderr)
        raise SystemExit('%d string(s) not written; nothing saved' % len(bad))
    if len(out) != len(d):
        raise SystemExit('internal error: size changed')
    if os.path.exists(a.out):
        raise SystemExit(a.out + ' exists; pick a new output name')
    with open(a.out, 'wb') as f:
        f.write(out)
    print('%s: %s layout, %d strings changed -> %s' % (a.file, kind, changed, a.out))


def main(argv=None):
    ap = argparse.ArgumentParser(description='Export and re-import .STR string pools.')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('export', help='write the strings to a text file')
    p.add_argument('file'); p.add_argument('out')
    p.add_argument('--encoding', default='cp932')
    p.set_defaults(fn=cmd_export)
    p = sub.add_parser('import', help='write edited strings back in place')
    p.add_argument('file'); p.add_argument('txt'); p.add_argument('out')
    p.add_argument('--encoding', default='cp932')
    p.add_argument('--spill', action='store_true', help='allow running on into following empty slots')
    p.set_defaults(fn=cmd_import)
    a = ap.parse_args(argv)
    a.fn(a)


if __name__ == '__main__':
    main()
