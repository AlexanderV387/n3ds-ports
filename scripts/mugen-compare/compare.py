#!/usr/bin/env python3
"""Compare a MUGEN capture (mugen-cap.sh) with a simulator run, tick by tick.

compare.py MUGEN_TXT SIM_TXT STATE "e1;e2;..." [OUT]
Both hold, per tick, the values of: teamside; gametime; stateno; e1; e2...
Aligned on the first tick P1 is in STATE (then the shift of -3..3 ticks that
matches best); every column that differs is listed.
"""
import os, re, sys

def mugen_rows(path):
    rows, last_gt = [], None
    for line in open(path):
        parts = line.split(None, 1)
        if len(parts) < 2:
            continue
        vals = [int(v) for v in re.findall(r'-?\d+', parts[1])]
        if len(vals) < 3 or vals[0] != 1:
            continue
        if vals[1] == last_gt:
            continue  # a step that did not advance
        last_gt = vals[1]
        rows.append(vals)
    return rows

def sim_rows(path):
    rows = []
    for line in open(path):
        if line.startswith('clip'):
            rows.append([int(float(v)) for v in re.findall(r'-?\d+(?:\.\d+)?', line[4:])])
    return rows

def anchor(rows, state):
    for i, r in enumerate(rows):
        if r[2] == state:
            return i
    return None

def main():
    mpath, spath, state, exprs = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
    out = open(sys.argv[5], 'w') if len(sys.argv) > 5 else sys.stdout
    names = ['stateno'] + [e.strip() for e in exprs.split(';') if e.strip()]
    m, s = mugen_rows(mpath), sim_rows(spath)
    # by gametime: MUGEN ticks the OCR could not read (a white flash) are
    # left out, not shifted into the next ones
    am, as_ = anchor(m, state), anchor(s, state)
    if am is None or as_ is None:
        print('P1 never in state %d (MUGEN %s, sim %s)' % (state, am, as_), file=out)
        return 1
    M = {r[1]: r for r in m}
    S_ = {r[1]: r for r in s}
    mg0, sg0 = m[am][1], s[as_][1]
    n = min(m[-1][1] - mg0, s[-1][1] - sg0) + 1 - 3
    def diff(mr, sr):
        return [c for c in range(2, len(names) + 2) if c < len(mr) and c < len(sr) and mr[c] != sr[c]]
    best = None
    for off in range(-6, 7):
        bad = 0
        for k in range(n):
            if mg0 + k in M and sg0 + k + off in S_:
                bad += len(diff(M[mg0 + k], S_[sg0 + k + off]))
        if best is None or (bad, abs(off)) < (best[0], abs(best[1])):
            best = (bad, off)
    bad, off = best
    if os.environ.get('SHIFT'):
        off = int(os.environ['SHIFT'])
    print('%d ticks from P1 entering %d; sim shifted %+d tick(s); %d differing values' % (n, state, off, bad), file=out)
    first = {}
    for k in range(n):
        mr = M.get(mg0 + k)
        sr = S_.get(sg0 + k + off, [])
        if mr is None:
            print('%3d  (MUGEN not read)' % k, file=out)
            continue
        diffs = []
        for c in diff(mr, sr):
            name = names[c - 2]
            diffs.append('%s M %d S %d' % (name, mr[c], sr[c]))
            first.setdefault(name, k)
        print('%3d  %s' % (k, '; '.join(diffs) if diffs else 'ok'), file=out)
    if first:
        print('first difference per value: ' + ', '.join('%s at %d' % (n_, k) for n_, k in sorted(first.items(), key=lambda x: x[1])), file=out)
    return 0

if __name__ == '__main__':
    sys.exit(main())
