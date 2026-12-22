"""contchar.py CHARSDIR: t_cont, a copy of CHARSDIR/kfm that dies as each
round starts when it is player 1 (for the continue screen)"""
import shutil,sys,re,os
d=sys.argv[1]; t=d+'/t_cont'
shutil.rmtree(t,ignore_errors=True); shutil.copytree(d+'/kfm',t); os.rename(t+'/kfm.def',t+'/t_cont.def')
rd=lambda p: open(p,encoding='latin-1',newline='').read()
def wr(p,s): open(p,'w',encoding='latin-1',newline='').write(s)
s=rd(t+'/t_cont.def')
s=re.sub(r'(?m)^name = [^\r\n]*','name = "t_cont"',s); s=re.sub(r'(?m)^displayname = [^\r\n]*','displayname = "Cont"',s); s=re.sub(r'(?m)^intro\.storyboard',';intro.storyboard',s)
wr(t+'/t_cont.def',s)
wr(t+'/kfm.cns',rd(t+'/kfm.cns')+'''
[Statedef -2]

[State -2, die]
type = LifeSet
trigger1 = teamside = 1 && roundstate = 2 && stateno = 0 && alive
value = 0
''')
