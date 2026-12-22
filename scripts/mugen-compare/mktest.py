#!/usr/bin/env python3
"""Make a test copy of a character for the MUGEN / simulator comparison.

mktest.py SRC_DIR NAME --roots R1 [R2 ...] [--state N] [--dist D]
          [--exprs "e1;e2;..."] [--dummy]

The copy (NAME, in each root's chars dir) has its own clipboard controllers
made Null, and gets, at the start of its [Statedef -2]:
  - DisplayToClipboard / AppendToClipboard lines with the expressions,
    6 per line, only numbers (read back from screenshots by mugen-ocr.py);
  - for P1 (teamside 1): on command "x" while in control, PosAdd to
    distance D from P2 (if --dist) and ChangeState to N (if --state);
  - for P2 (teamside 2) with --dummy: no control, so it just stands;
    with --life L its life is kept at L until it is hit (a KO).
Expressions are separated by ';' (they can hold commas).
"""
import argparse, os, re, shutil, sys

def read(p):
    return open(p, encoding='latin-1').read()

def write(p, s):
    open(p, 'w', encoding='latin-1', newline='').write(s)

def def_file(d):
    defs = [f for f in os.listdir(d) if f.lower().endswith('.def')]
    name = os.path.basename(d.rstrip('/')).lower()
    for f in defs:
        if f[:-4].lower() == name:
            return f
    # the def that has a [Files] group
    for f in defs:
        if re.search(r'(?im)^\s*\[\s*files\s*\]', read(os.path.join(d, f))):
            return f
    sys.exit('no .def in ' + d)

def files_section(text):
    m = re.search(r'(?ims)^\s*\[\s*files\s*\](.*?)(?=^\s*\[|\Z)', text)
    out = {}
    for line in m.group(1).splitlines():
        line = line.split(';')[0].strip()
        if '=' in line:
            k, v = line.split('=', 1)
            out[k.strip().lower()] = v.strip().strip('"')
    return out

def find_file(d, rel):
    p = os.path.join(d, rel.replace('\\', '/'))
    if os.path.exists(p):
        return p
    # case-insensitive lookup
    cur = d
    for part in rel.replace('\\', '/').split('/'):
        hits = [x for x in os.listdir(cur) if x.lower() == part.lower()]
        if not hits:
            return None
        cur = os.path.join(cur, hits[0])
    return cur

def block(exprs, state, dist, dummy, life=None):
    out = []
    # MUGEN shows the last lines of the clipboard and the last one is cut
    # at the screen's bottom: two long lines (AppendToClipboard without a
    # newline continues the line), at most 6 params per controller.
    half = (len(exprs) + 1) // 2
    segs = []
    for line, part in enumerate([exprs[:half], exprs[half:]]):
        for i in range(0, len(part), 6):
            segs.append((line > 0 and i == 0, part[i:i + 6]))
    for n, (newline, chunk) in enumerate(segs):
        out.append('[State -2, cmp clip %d]\ntype = %s\ntrigger1 = 1\ntext = "%s%s"\nparams = %s\nignorehitpause = 1\n'
                   % (n, 'DisplayToClipboard' if n == 0 else 'AppendToClipboard',
                      '\\n' if newline else ('' if n == 0 else ' '), ' '.join(['%d'] * len(chunk)), ', '.join(chunk)))
    # its own command (the character's "x" can be another button), and
    # without ctrl: the character's -3 may take the button first
    go = 'teamside = 1 && roundstate = 2 && command = "cmpgo"'
    if dist is not None:
        out.append('[State -2, cmp dist]\ntype = PosAdd\ntrigger1 = %s\nx = (p2dist x) - %s\nignorehitpause = 1\n' % (go, dist))
    if state is not None:
        out.append('[State -2, cmp go]\ntype = ChangeState\ntrigger1 = %s\nvalue = %s\nctrl = 0\n' % (go, state))
    if dummy == 'stand':
        out.append('[State -2, cmp dummy]\ntype = CtrlSet\ntrigger1 = teamside = 2\nvalue = 0\nignorehitpause = 1\n')
    if life is not None:
        # its life kept at LIFE until it is hit (a KO in one hit)
        out.append('[State -2, cmp life]\ntype = LifeSet\ntrigger1 = teamside = 2 && roundstate = 2 && life > %s && movetype != H\nvalue = %s\nignorehitpause = 1\n' % (life, life))
    if not out:
        # MUGEN refuses a statedef without controllers
        out.append('[State -2, cmp none]\ntype = Null\ntrigger1 = 0\n')
    return '\n'.join(out) + '\n'

def make(src, root, name, exprs, state, dist, dummy, life=None):
    dst = os.path.join(root, name)
    if os.path.exists(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)
    old_def = def_file(dst)
    deftext = read(os.path.join(dst, old_def))
    os.rename(os.path.join(dst, old_def), os.path.join(dst, name + '.def'))
    files = files_section(deftext)
    keys = ['cmd', 'cns', 'st'] + ['st%d' % i for i in range(0, 13)]
    hdr = re.compile(r'(?im)^\s*\[\s*statedef\s+-2\s*[\],]')
    blk = block(exprs, state, dist, dummy, life)
    # a dummy that guards keeps its control (back is held all along) and
    # does not walk: its walking speeds 0
    if dummy == 'guard' and files.get('cns'):
        p = find_file(dst, files['cns'])
        t = read(p)
        t = re.sub(r'(?im)^(\s*walk\.(fwd|back)\s*=\s*)[^;\n]*', r'\g<1>0', t)
        write(p, t)
    # the character's own clipboard controllers (debug info) would write
    # over ours: Null in the copy
    clip = re.compile(r'(?im)^(\s*type\s*=\s*)(DisplayToClipboard|AppendToClipboard|ClearClipboard)\b')
    seen = set()
    for k in keys:
        if k in files and files[k]:
            p = find_file(dst, files[k])
            if p and p not in seen:
                seen.add(p)
                t = read(p)
                if clip.search(t):
                    write(p, clip.sub(r'\1Null', t))
    # the button x as a command of its own, before the cmd's states
    if files.get('cmd'):
        p = find_file(dst, files['cmd'])
        if p:
            t = read(p)
            m = re.search(r'(?im)^\s*\[\s*statedef', t)
            cmdblk = '\n[Command]\nname = "cmpgo"\ncommand = x\ntime = 1\n\n'
            write(p, t[:m.start()] + cmdblk + t[m.start():] if m else t + cmdblk)
    for k in keys:
        if k not in files or not files[k]:
            continue
        p = find_file(dst, files[k])
        if not p:
            continue
        t = read(p)
        m = hdr.search(t)
        if m:
            end = t.find('\n', m.end())
            end = len(t) if end < 0 else end + 1
            write(p, t[:end] + '\n' + blk + '\n' + t[end:])
            return p
    # no -2 anywhere: a file of its own
    free = next(k for k in ['st%d' % i for i in range(1, 13)] if k not in files)
    write(os.path.join(dst, 'cmptest.cns'), '[Statedef -2]\n\n' + blk)
    deftext = re.sub(r'(?im)^(\s*\[\s*files\s*\][^\n]*\n)', r'\1%s = cmptest.cns\n' % free, deftext, count=1)
    write(os.path.join(dst, name + '.def'), deftext)
    return os.path.join(dst, 'cmptest.cns')

if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('src')
    a.add_argument('name')
    a.add_argument('--roots', nargs='+', required=True)
    a.add_argument('--state')
    a.add_argument('--dist')
    a.add_argument('--exprs', default='')
    a.add_argument('--life')
    a.add_argument('--dummy', nargs='?', const='stand', default=None,
                   help='stand (no control) or guard (control, no walking)')
    o = a.parse_args()
    exprs = [e.strip() for e in o.exprs.split(';') if e.strip()]
    for r in o.roots:
        print(make(o.src, r, o.name, exprs, o.state, o.dist, o.dummy, o.life))
