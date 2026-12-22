"""xpgen3.py: batteries f*: ExplodBindTime, helpers' explods, no postype and bindID"""
S='/tmp/claude-0/s/542574617194/scratchpad/xp/'
def head(st,vel='0,0',anim=9999): return '[Statedef %d]\ntype = S\nphysics = N\nmovetype = I\nanim = %d\nctrl = 0\nvelset = %s\nsprpriority = 0\n\n'%(st,anim,vel)
def ct(t,trig,**k): return '[State 5555, c]\ntype = %s\ntrigger1 = %s\n'%(t,trig)+''.join('%s = %s\n'%(a.replace('__','.'),b) for a,b in k.items())+'\n'
def ex(c,trig='time = 0',**k):
    d=dict(anim=9000+c,removetime=-1); d.update(k); return ct('Explod',trig,**d)
def he(i,st,trig='time = 0',**k):
    d=dict(id=i,stateno=st,postype='p1',helpertype='normal',keyctrl=0,ownpal=1); d.update(k); return ct('Helper',trig,**d)
def save(n,t): open(S+n+'.cns','w').write(t)
