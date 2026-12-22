"""cmtok.py NAME...: which single symbols MUGEN sees each tick, against a model of it."""
import os,sys
os.environ.setdefault('CMDS','tokens.txt')
from cmdata import *
DIR={'R':'F','L':'B','D':'D','U':'U'}
def dirname(S):
    s=set(S)
    if 'U' in s and 'D' in s: s-={'U','D'}
    if 'L' in s and 'R' in s: s-={'L','R'}
    return ''.join(DIR[c] for c in 'UDLR' if c in s)
def dtok(n):
    """the symbols a direction is"""
    if not n: return []
    return [n]+['$'+c for c in n]+(['$'+n] if len(n)==2 else [])
class Model:
    """Keys go through a queue, one change a tick, named F and B as faced when pressed."""
    V=dict(rel=1)
    def __init__(s): s.q=[];s.prev=frozenset();s.last='';s.pend=[];s.since={};s.now=0;s.charge=0;s.right=1
    def step(s,h,right=1):
        s.now+=1; s.charge=0; turn=bool(right)!=bool(s.right); s.right=right
        nm=lambda k,r: {'L':'B','R':'F'}[k] if r and k in 'LR' else {'L':'F','R':'B'}[k] if k in 'LR' else k
        s.across=bool(s.prev&set('LR'))
        if turn:
            # one held across the turn: up and down again, without being seen
            for k in 'LR':
                if k in s.prev: s.q+=[(nm(k,not right),0,1),(nm(k,right),1,1)]
        s.q+=[(nm(k,right),0,0) for k in sorted(s.prev-h)]+[(nm(k,right),1,0) for k in sorted(h-s.prev)]; s.prev=h
        e=s.q.pop(0) if s.q else None; s.e=e
        if e and e[1]: s.since[e[0]]=s.now
        elif e: s.charge=s.now-s.since.get(e[0],s.now)
        S=dirname(''.join({'L':'R','R':'L'}.get(c,c) if not right else c for c in h)); out=set(); fire=False
        btn=e and e[0] not in 'UDFB'
        held=turn and s.across
        if btn and held:
            if not e[1]: out.add('~'+e[0])
        elif held:
            if S!=s.last: out|={'~'+t for t in dtok(s.last)}; s.last=S
        elif btn:
            if e[1]: s.pend.append(e[0])
            else: out.add('~'+e[0])
        elif S!=s.last:
            out|={'~'+t for t in dtok(s.last)}|set(dtok(S)); s.last=S; fire=not S
        elif e:
            if not e[2]: out|={('' if e[1] else '~')+t for t in dtok(e[0])}
        else: fire=True
        if fire: out|=set(s.pend); s.pend=[]
        return out
if __name__=='__main__':
    TK={n:i for i,n in enumerate(NAMES) if '/' not in n and ',' not in n and '+' not in n}
    for nm in sys.argv[1:]:
        D=load(nm); m=Model(); bad=0
        for k,(h,a,_) in enumerate(D):
            w=m.step(h,_%10!=0)&set(TK)
            if a is None: continue
            g={n for n,i in TK.items() if i in a}
            if g!=w:
                bad+=1
                if bad<=int(os.environ.get('MAX','25')): print(nm,k,'held','>'.join(''.join(sorted(D[j][0])) or '-' for j in range(max(0,k-5),k+1)).ljust(26),'pop',m.e,'extra',sorted(g-w),'missing',sorted(w-g))
        print(nm,len(D),'bad',bad)
