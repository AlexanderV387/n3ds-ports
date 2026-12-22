#!/usr/bin/env python3
"""fxpatch.py DATADIR...: adds the test character's coloured sprites (7700,c) and
animations (9000+c; 9100: 1,2,3,4 four ticks each) to a test copy's fightfx.sff/.air;
the originals stay as .orig"""
import os,shutil,sys
from xpchar import sff,COLOURS
for d in sys.argv[1:]:
    for e in ('sff','air'):
        f=f'{d}/fightfx.{e}'
        if not os.path.exists(f+'.orig'): shutil.copy(f,f+'.orig')
    sff(d+'/fightfx.sff.orig',d+'/fightfx.sff')
    with open(d+'/fightfx.air','w',encoding='latin-1') as f:
        f.write(open(d+'/fightfx.air.orig',encoding='latin-1').read())
        for c in range(len(COLOURS)): f.write('\n[Begin Action %d]\n7700,%d, 0,0, 12\n'%(9000+c,c))
