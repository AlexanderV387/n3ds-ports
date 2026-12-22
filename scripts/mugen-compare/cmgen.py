#!/usr/bin/env python3
"""cmgen.py CHARSDIR...: the character t_cm, whose clipboard shows which of
the commands in cm/commands.txt are active; and cmgen.py --script NAME SEED TICKS:
the input script cm/NAME.keys ("tick:key,key" on each change)."""
import os, random, re, shutil, sys
S = '/tmp/claude-0/s/542574617194/scratchpad'

def commands():
    out = []
    for l in open(S + '/cm/' + os.environ.get('CMDS', 'commands.txt')):
        l = l.split('#')[0].strip()
        if not l: continue
        p = l.split(';')
        opt = dict(x.split('=') for x in p[1:] if x.strip())
        opt = {k.strip(): int(v) for k, v in opt.items()}
        # two commands of one name: "A | B"
        out.append(([c.strip() for c in p[0].split('|')], opt.get('t', 15), opt.get('b', 1)))
    return out
PER = 10

def char(root):
    src = S + '/run/assets/chars/kfm'
    dst = root + '/t_cm'
    if os.path.exists(dst): shutil.rmtree(dst)
    shutil.copytree(src, dst)
    os.rename(dst + '/kfm.def', dst + '/t_cm.def')
    cs = commands()
    cmd = '[Remap]\nx=x\ny=y\nz=z\na=a\nb=b\nc=c\ns=s\n\n[Defaults]\ncommand.time = 15\ncommand.buffer.time = 1\n\n'
    for i, (alts, t, b) in enumerate(cs):
        for c in alts:
            cmd += '[Command]\nname = "c%d"\ncommand = %s\ntime = %d\nbuffer.time = %d\n\n' % (i, c, t, b)
    for n in ('holdfwd', 'holdback', 'holdup', 'holddown'):
        cmd += '[Command]\nname = "%s"\ncommand = /$%s\ntime = 1\n\n' % (n, {'holdfwd': 'F', 'holdback': 'B', 'holdup': 'U', 'holddown': 'D'}[n])
    # kfm's own states ask for these
    used = set(re.findall(r'(?i)command *!?= *"([^"]*)"', re.sub(r';.*', '', open(dst + '/kfm.cns', encoding='latin-1').read())))
    for n in sorted(used - {'holdfwd', 'holdback', 'holdup', 'holddown'}):
        cmd += '[Command]\nname = "%s"\ncommand = s\ntime = 1\n\n' % n
    cmd += '[Statedef -1]\n\n[State -1, n]\ntype = Null\ntrigger1 = 0\n'
    open(dst + '/kfm.cmd', 'w').write(cmd)
    ex = ['teamside', 'gametime', os.environ.get('COL3', 'facing + 1 + 10*hitpausetime')]
    for k in range(0, len(cs), PER):
        ex.append('+'.join('%d*(command="c%d")' % (1 << j, k + j) for j in range(min(PER, len(cs) - k))))
    half = (len(ex) + 1) // 2
    st = '[Statedef -2]\n\n'
    n = 0
    for line, part in enumerate((ex[:half], ex[half:])):
        for i in range(0, len(part), 4):
            nl = line > 0 and i == 0
            ps = part[i:i + 4]
            st += '[State -2, c%d]\ntype = %s\ntrigger1 = 1\ntext = "%s%s"\nparams = %s\nignorehitpause = 1\n\n' % (n, 'AppendToClipboard' if n else 'DisplayToClipboard', '\\n' if nl else (' ' if n else ''), ' '.join(['%d'] * len(ps)), ', '.join(ps))
            n += 1
    st += '[State -2, still]\ntype = CtrlSet\ntrigger1 = 1\nvalue = 0\nignorehitpause = 1\n\n' + os.environ.get('EXTRA', '')
    open(dst + '/cm.cns', 'w').write(st)
    d = open(dst + '/t_cm.def', encoding='latin-1').read()
    d = re.sub(r'(?im)^(\s*\[\s*files\s*\][^\n]*\n)', r'\1st1 = cm.cns\n', d, count=1)
    open(dst + '/t_cm.def', 'w', encoding='latin-1').write(d)

MOTIONS = ['D DR R', 'D DL L', 'R D DR', 'L D DL', 'R DR D DL L', 'L DL D DR R', 'R - R', 'L - L', 'D - D', 'D DR R D DR R',
           'R - L', 'L R', 'D U', 'L - R', 'D R', 'R D L', 'DR', 'R', 'D', 'L', 'U', 'R D', 'L R L R', 'D DR', 'R -', 'D -', 'R UR U', 'DL DR']
def script(name, seed, ticks):
    r = random.Random(seed)
    ev = [(4, frozenset())]
    t = 6
    held = frozenset()
    def dirs(m): return frozenset() if m == '-' else frozenset(m)
    while t < ticks:
        base = r.choice([1, 2, 2, 3, 3, 5])
        steps = [(dirs(m), max(1, base + r.choice([-1, 0, 0, 1]))) for m in r.choice(MOTIONS).split()]
        if r.random() < .12: steps.insert(0, (dirs(r.choice(['L', 'D', 'DL', 'R'])), r.choice([9, 10, 11, 12, 20])))
        T = t
        track = []
        for d, n in steps:
            track.append((T, d)); T += n
        end = T
        if r.random() < .75: track.append((end, frozenset())); end += r.choice([0, 1, 3, 6])
        # buttons: at the end of the motion mostly
        bt = []
        for k in range(r.choice([0, 1, 1, 1, 2, 3])):
            b0 = max(t, T + r.choice([-2, -1, 0, 0, 1, 2, 4]) + k * r.choice([0, 1, 2, 4]))
            bt.append((b0, b0 + r.choice([1, 2, 2, 4, 7]), r.choice(['x', 'x', 'y', 'a', 'b'])))
            end = max(end, bt[-1][1])
        for u in range(t, end + 1):
            d = frozenset()
            for a, dd in track:
                if a <= u: d = dd
            s = d | frozenset(b for a, z, b in bt if a <= u < z)
            if s != held: ev.append((u, s)); held = s
        t = end + 1 + r.choice([0, 0, 1, 3, 8, 16])
    open(S + '/cm/%s.keys' % name, 'w').write('\n'.join('%d:%s' % (a, ','.join(sorted(b))) for a, b in ev if a < ticks) + '\n')

if __name__ == '__main__':
    if sys.argv[1] == '--script': script(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    else:
        for r in sys.argv[1:]: char(r)
