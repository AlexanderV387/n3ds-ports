# gen.py ROOT…: t_rwN, N 1 lying 2 airborne 3 the winner without control 4 lying in its own state: a KO that never gets to 5150
import os,re,shutil,sys
S='/tmp/claude-0/s/542574617194/scratchpad'
KFM=S+'/mugenrun/mugen-1.1b1/chars/kfm'
def sc(kind,trig,extra=''):
    return '[State x, %s]\ntype = %s\n%s\nignorehitpause = 1\n%s\n\n'%(kind,kind,'\n'.join('trigger1 = '+t for t in trig),extra)
def make(root,n):
    d='%s/t_rw%d'%(root,n); shutil.rmtree(d,ignore_errors=True); shutil.copytree(KFM,d); os.rename(d+'/kfm.def',d+'/t_rw%d.def'%n)
    p=d+'/kfm.cns'; s=open(p,encoding='latin1').read()
    a=sc('VarAdd',['roundstate = 2'],'v = 30\nvalue = 1')
    a+=sc('VarSet',['roundstate = 3','var(50) = 0'],'v = 50\nvalue = gametime')
    a+=sc('VarSet',['roundstate = 4','var(51) = 0'],'v = 51\nvalue = gametime')
    a+=sc('VarSet',['stateno = [180,189]','var(52) = 0'],'v = 52\nvalue = gametime')
    a+=sc('DisplayToClipboard',['teamside = 1'],'text = "KO %d WIN %d POSE %d now %d"\nparams = var(50),var(51),var(52),gametime')
    a+=sc('PosSet',['teamside = 1','var(30) = 60'],'x = -20\ny = 0')+sc('PosSet',['teamside = 2','var(30) = 60'],'x = 20\ny = 0')
    a+=sc('ChangeState',['teamside = 1','var(30) = 62'],'value = 5555')
    m=re.search(r'(?im)^\[statedef -3\][^\n]*\n',s); s=s[:m.end()]+'\n'+a+s[m.end():]
    s+='\n[Statedef 5555]\ntype = S\nmovetype = A\nphysics = S\nanim = 200\nctrl = 0\n\n'
    s+=sc('HitDef',['time = 1'],'attr = S,NA\nhitflag = MAFP\ndamage = 1\npausetime = 0,0\nsparkno = -1\np2stateno = 5570\nground.velocity = 0')
    s+=sc('TargetLifeAdd',['time = 20'],'value = -9999')
    if n!=3: s+=sc('ChangeState',['time = 40'],'value = 0\nctrl = 1')
    s+='[Statedef 5570]\ntype = %s\nmovetype = H\nphysics = N\nanim = 5110\nvelset = 0,0\nctrl = 0\n\n'%('A' if n==2 else 'L')
    s+=sc('Null',['1'])
    if n==2: s+=sc('PosSet',['1'],'y = -30')
    if n==3: s+=sc('SelfState',['time = 30'],'value = 5110')
    if n==4: s+=sc('SelfState',['time = 5'],'value = 5571')
    s+='[Statedef 5571]\ntype = L\nmovetype = H\nphysics = N\nanim = 5110\nvelset = 0,0\nctrl = 0\n\n'+sc('Null',['1'])
    open(p,'w',encoding='latin1').write(s)
for r in sys.argv[1:]:
    for n in (1,2,3,4): make(r,n)
