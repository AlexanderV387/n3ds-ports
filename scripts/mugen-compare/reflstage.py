"""stages refl128, refl200, refl256: a flat floor (two colours, left and right) with that reflection; battery rf"""
import sys,re
sys.path.insert(0,'.')
import xpchar
from xpchar import sff
from xpgen3 import *
S='/tmp/claude-0/s/542574617194/scratchpad'
def flat(w,h,colour):
    import struct
    c=[(255,0,255),(0,255,132),(0,255,255)].index(tuple(colour)) if tuple(colour) in [(255,0,255),(0,255,132),(0,255,255)] else 9
    return small(60,60,[(40,80,160),(160,80,40)][c] if c<2 else colour)
small=xpchar.pcx; xpchar.pcx=flat
q=open(S+'/run/assets/stages/zoom3.def').read().replace('spriteno = 0, 0','spriteno = 0, 1').replace('spr = kfm.sff','spr = refl.sff'); q=re.sub(r'(?mi)^ *(zoomout|zoomin) *=.*$',r'\1 = 1',q)
q=re.sub(r'(?ms)^\[Reflection\].*?(?=^\[)','',q)
E=''.join('\n[BG f%d]\ntype = normal\nspriteno = 7700,%d\nstart = %d,120\ndelta = 0,0\ntile = %d,3\n'%(c,c,x,n) for c,x,n in((0,-156,3),(1,24,3)))
for r in (S+'/run/assets/stages/',S+'/mugenrun/mugen-1.1b1/stages/'):
    sff(S+'/run/assets/data/fightfx.sff.orig',r+'refl.sff')
    for i in (128,200,256): open(r+'refl%d.def'%i,'w').write(q.replace('[Shadow]','[Reflection]\nintensity = %d\n\n[Shadow]'%i,1)+E)
save('rf',head(5555)+ct('VelSet','time = 0',x=0))
