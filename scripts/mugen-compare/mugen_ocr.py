#!/usr/bin/env python3
"""Read the number lines MUGEN's debug display shows (the clipboard of
DisplayToClipboard) from screenshots: a 3x5 pixel font, digits and '-'.

mugen_ocr.py calibrate IMAGE "TEXT"   -> writes glyphs.json (next to this file)
mugen_ocr.py read IMAGE...            -> one line per image: the number rows,
                                          rows separated by ' | '
"""
import json, os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
GLYPHS = os.path.join(HERE, 'glyphs.json')

def bands(img):
    im = img.convert('RGB')
    w, h = im.size
    px = im.load()
    lit = [[sum(px[x, y]) > 300 for x in range(w)] for y in range(h)]
    rows = [any(r) for r in lit]
    out, y = [], 0
    while y < h:
        if rows[y]:
            y0 = y
            while y < h and rows[y]:
                y += 1
            out.append([lit[yy] for yy in range(y0, y)])
        else:
            y += 1
    return out

def glyphs_of(band):
    w = len(band[0])
    cols = [any(r[x] for r in band) for x in range(w)]
    out, x, last = [], 0, None
    while x < w:
        if cols[x]:
            x0 = x
            while x < w and cols[x]:
                x += 1
            key = '/'.join(''.join('#' if r[xx] else '.' for xx in range(x0, x)) for r in band)
            out.append((x0, x, key))
        else:
            x += 1
    return out

def decode(band, table, unknown=None):
    text, prev = '', None
    for x0, x1, key in glyphs_of(band):
        if key not in table and unknown is None:
            return None
        if prev is not None and x0 - prev >= 3:
            text += ' '
        text += table.get(key, unknown)
        prev = x1
    return text

def calibrate(image, text):
    table = {}
    want = text.replace(' ', '')
    for band in bands(Image.open(image)):
        gs = glyphs_of(band)
        if len(gs) == len(want):
            for (_, _, key), ch in zip(gs, want):
                table[key] = ch
    if not table:
        sys.exit('no row with %d glyphs' % len(want))
    json.dump(table, open(GLYPHS, 'w'), indent=0)
    print(len(table), 'glyphs:', ''.join(sorted(set(table.values()))))

def read_rows(image, table):
    rows = []
    for band in bands(Image.open(image)):
        if len(band) != 5:
            continue
        t = decode(band, table)
        if t is not None and t.strip():
            rows.append([int(v) for v in t.split()])
    return rows

if __name__ == '__main__':
    if sys.argv[1] == 'calibrate':
        calibrate(sys.argv[2], sys.argv[3])
    else:
        table = json.load(open(GLYPHS))
        for f in sys.argv[2:]:
            print(os.path.basename(f), ' | '.join(' '.join(map(str, r)) for r in read_rows(f, table)))
