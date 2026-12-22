"""cmmod.py NAME...: the commands of cm/$CMDS (default commands.txt) as a model of MUGEN's matching sees them"""
import os,sys,re,collections
os.environ.setdefault('CMDS','commands.txt')
from cmdata import *
from cmtok import Model
RAW={'F':'R','B':'L','D':'D','U':'U'}
def parse(c):
    st=[]
    for p in c.split(','):
        p=p.strip(); s=dict(gt=0,hold=0,rel=0,charge=0,keys=[])
        for part in p.split('+'):
            m=re.fullmatch(r'(>?)(/?)(~?)(\d*)(\$?)([A-Za-z]+)',part)
            g,h,r,n,d,k=m.groups()
            s['gt']|=bool(g); s['hold']|=bool(h); s['keys'].append((bool(r),d+k)); 
            if n: s['charge']=int(n)
        st.append(s)
    return st
class Cmd:
    def __init__(s,c,t,b,opt): s.st=parse(c); s.T=t; s.b=b; s.i=0; s.t=0; s.o=opt; s.buf=0; s.c=c
    def held(s,k,raw):
        d=dirnm(raw)
        if k[0].islower(): return k in raw
        if k[0]=='$': return all(c in d for c in k[1:])
        return d==k
    def match(s,step,tok,raw):
        if step['hold']:
            dirs=[k for _,k in step['keys'] if not k.islower()]
            if dirs: return any(s.held(k,raw) for k in dirs)
            return any(s.held(k,raw) for _,k in step['keys'])
        if step['charge'] and s.o['charge']//4<step['charge']//4: return False
        if len({r for r,_ in step['keys']})>1: return False
        return all((('~' if r else '')+k) in tok for r,k in step['keys'])
    def charge(s,step):
        r,k=step['keys'][0]; return s.o['hist'](k)>=step['charge']
    def step(s,tok,raw):
        if s.i:
            s.t+=1
            if s.t>=s.T+s.o.get('tx',1): s.i=0; s.t=0
        done=False; n=0
        while s.i<len(s.st) and s.match(s.st[s.i],tok,raw):
            s.i+=1; n+=1
            if s.i==1: s.t=0
            if n>=s.o.get('multi',1): break
        if s.i==len(s.st): done=True; s.i=0; s.t=0
        return done
from cmtok import dirname as dirnm
ALLK=['F','B','D','U','DF','DB','UF','UB','a','b','c','x','y','z','s']
class Cmd2(Cmd):
    """steps with marks, as Ikemen's"""
    def __init__(s,c,t,b,opt):
        Cmd.__init__(s,c,t,b,opt); new=[]
        single=lambda p: len(p['keys'])==1 and not p['keys'][0][1].islower() and not p['hold'] and not p['charge']
        for i,p in enumerate(s.st):
            if i and single(p) and single(s.st[i-1]) and p['keys']==s.st[i-1]['keys'] and p['gt']==s.st[i-1]['gt']:
                r,k=p['keys'][0]
                new.append(dict(p,gt=1,keys=[(not r,k)])); new.append(dict(p,gt=1))
            else: new.append(p)
        s.st=new; s.n=len(new); s.done=[0]*s.n; s.order=[]
        i=s.n-1
        while i>=0:
            if i>0 and s.d2b(new[i-1],new[i]):
                j=i-1
                while j>0 and s.d2b(new[j-1],new[j]): j-=1
                s.order+=list(range(j,i+1)); i=j-1
            else: s.order.append(i); i-=1
        s.t=0; s.wh=[0]*s.n
    def d2b(s,p,n):
        if n['hold'] and not s.o.get('h2',0): return False
        if any(k.islower() for _,k in p['keys']): return False
        if p['hold'] and s.o.get('h1',0): return False
        if {k for _,k in p['keys']}&{k for _,k in n['keys']}: return False
        if any(k.islower() and not r for r,k in n['keys']): return True
        return any(r for r,_ in p['keys']) and any(not r or k.islower() for r,k in n['keys'])
    def step(s,tok,raw):
        # done[i]: 0, or 1 + how long ago the first step of that try was
        T=s.T+s.o.get('tx',1)
        for i in range(s.n):
            if s.done[i]:
                s.done[i]+=1
                if s.done[i]-1>=T: s.done[i]=0
        if not tok and s.n>1: return False
        for i in s.order:
            if i and not s.done[i-1]: continue
            p=s.st[i]
            m=s.match(p,tok,raw)
            if i and m and s.st[i-1]['hold'] and s.o.get('hh',1) and not s.match(s.st[i-1],tok,raw) and not s.match(s.st[i-1],tok,s.o['prev']): m=False
            if p['gt'] and i and not s.done[i]:
                al=set(('~' if r else '')+k for r,k in p['keys'])
                if s.o.get('g$',1): al|={x.replace('$','') for x in al}
                if any(t not in al for t in tok if '$' not in t):
                    m=False; s.done[i-1]=0
            if m:
                if i: s.done[i]=s.done[i-1]; s.done[i-1]=0
                elif s.o.get('first',0) and any(s.done): pass
                else: s.done[0]=1
        fin=s.done[-1]
        if fin: s.done=[0]*s.n
        return bool(fin)
class Cmd3(Cmd2):
    """the holds apart: they only have to be held when the rest is complete"""
    def __init__(s,c,t,b,opt):
        Cmd2.__init__(s,c,t,b,opt); allst=s.st
        s.holds=[p for p in allst if p['hold']]; s.tail=allst[-1]['hold']
        s.st=[p for p in allst if not p['hold']]; s.n=len(s.st); s.done=[0]*s.n; s.multi=len(allst)>1; s.rest=0
        st=s.st; s.order=[]; i=s.n-1
        while i>=0:
            j=i
            while j>0 and s.d2b(st[j-1],st[j]): j-=1
            s.order+=list(range(j,i+1)); i=j-1
    def step(s,tok,raw):
        if not s.n: return (tok or not s.multi) and all(s.match(p,tok,raw) for p in s.holds)
        if s.multi and s.rest and s.o.get('rest',0): s.rest=0; return False
        T=s.T+s.o.get('tx',1); now=0
        for i in range(s.n):
            if s.done[i]:
                s.done[i]+=1
                if s.done[i]-1>=T: s.done[i]=0
        if s.multi and not tok: return False
        for i in s.order:
            if i and not s.done[i-1]: continue
            p=s.st[i]
            if s.match(p,tok,raw):
                if p['gt'] and i and not s.gtok(p,tok): s.done[i-1]=0; continue
                if i: s.done[i]=s.done[i-1]; s.done[i-1]=0
                else: s.done[0]=1
                now|=1<<i
            elif p['gt'] and i and not now>>(i-1)&1: s.done[i-1]=0
        if s.done[-1]:
            if all(s.match(p,tok,raw) for p in s.holds): s.done=[0]*s.n; s.rest=1; return True
            if not s.tail: s.done[-1]=0
        return False
    def gtok(s,p,tok):
        al=set(('~' if r else '')+k for r,k in p['keys']); al|={x.replace('$','') for x in al}
        return s.o.get('gl',0) or all(t in al for t in tok if '$' not in t)
def run(nm,opt,only=None,show=0):
    D=load(nm); tm=Model(); cs=[]; hist=collections.Counter()
    for alts,t,b in C: cs.append([(Cmd3 if opt.get('v',3)==3 else Cmd2)(a,t,b,opt) for a in alts])
    heldt=collections.Counter(); opt['hist']=lambda k: hist[k]
    bufs=[0]*len(cs); bad=collections.Counter(); ex={}; pos=collections.Counter()
    for k,(h,a,_) in enumerate(D):
        rt=_%10!=0; tok=tm.step(h,rt)
        if not rt: h=frozenset({'L':'R','R':'L'}.get(c,c) for c in h)
        d=dirnm(h)
        act=set()
        for i,alts in enumerate(cs):
            if bufs[i] and not (k and D[k-1][2]>9): bufs[i]-=1
            opt['charge']=tm.charge; opt['prev']=D[k-1][0] if k else h
            for c in alts:
                if c.step(tok,h):
                    bufs[i]=c.b
                    if opt.get('same',1):
                        for o in alts: o.done=[0]*o.n
            if bufs[i]: act.add(i)
        for key in ['F','B','D','U','DF','DB','UF','UB','$F','$B','$D','$U','x','y','a','b']:
            on=(key in h) if key.islower() else (all(c in d for c in key[1:]) if key[0]=='$' else d==key)
            hist[key]=hist[key]+1 if on else hist[key] if ('~'+key) not in tok and key in hist and False else (hist[key]+1 if on else 0)
        if a is None: continue
        for i in range(len(cs)):
            if i in a: pos[i]+=1
            if (i in a)!=(i in act):
                bad[i]+=1; ex.setdefault(i,[]).append(('+' if i in a else '-')+str(k))
    return bad,ex,pos
if __name__=='__main__':
    import signal; signal.signal(signal.SIGPIPE,signal.SIG_DFL)
    opt=dict(x.split('=') for x in sys.argv[2:]); opt={k:int(v) for k,v in opt.items()}
    for nm in sys.argv[1].split(','):
        Model.V['rel']=opt.get('rel',1)
        bad,ex,pos=run(nm,opt); print(nm,'commands wrong',len(bad),'ticks',sum(bad.values()))
        for i in sorted(bad): print('  %-26s %3d of %3d  %s'%(NAMES[i],bad[i],pos[i],' '.join(ex[i][:9])))
