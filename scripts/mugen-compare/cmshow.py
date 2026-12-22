#!/usr/bin/env python3
"""cmshow.py NAME [from to] [m|s]: what is held and what is active, by tick (not the holds)"""
import sys
from cmdata import *
D = load(sys.argv[1], '.' + (sys.argv[4] if len(sys.argv) > 4 else 'm')); a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, len(D))
for k in range(a, min(b, len(D))):
    h, s, f = D[k]
    if s is None or h or s: print(k, ','.join(sorted(h)).ljust(6), '  '.join(NAMES[i] for i in sorted(s) if NAMES[i][0] != '/' or '+' in NAMES[i]) if s is not None else '??')
