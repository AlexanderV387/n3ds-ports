"""shadowstages.py: from refl200 (reflstage.py), the stages for the shadows'
batteries: refls, reflc (a shadow on the reflection, black and colored), sha,
shb, shc (no reflection), shd, she (sha with other mugenversions), shg (no
[Shadow] section: its defaults). In both stages folders."""
import re
S='/tmp/claude-0/s/542574617194/scratchpad/'
q=open(S+'run/assets/stages/refl200.def').read()
SH=r'(?ms)^\[Shadow\].*?(?=^\[)'
def shadow(t,i,c): return re.sub(SH,'[Shadow]\nintensity = %d\ncolor = %s\nyscale = .4\nfade.range = 0,0\n\n'%(i,c),t)
flat=re.sub(r'(?ms)^\[Reflection\].*?(?=^\[)','',q)
sha=shadow(flat,128,'60,100,30'); ver=lambda v: re.sub(r'(?mi)^mugenversion.*$',v,sha)
out={'refls':shadow(q,128,'0,0,0'),'reflc':shadow(q,128,'60,100,30'),'sha':sha,'shb':shadow(flat,64,'255,0,0'),'shc':shadow(flat,200,'128,128,128'),
     'shd':ver(''),'she':ver('mugenversion = 1.0'),'shg':re.sub(SH,'',q)}
for r in (S+'run/assets/stages/',S+'mugenrun/mugen-1.1b1/stages/'):
    for n,t in out.items(): open(r+n+'.def','w').write(t)
