"""teamgen.py CHARSDIR...: ta to tf, copies of kfm for the team modes: each
shows on its clipboard who it is and what the triggers say, and dies, or has
its life and power set, as RULES say (name, first tick of RoundState 2 +
ticks, condition, what: "LifeSet|0" or "PosAdd|x = 5;y = 0"). STILL=1: none moves."""
import shutil,sys,re,os
RULES={ # name: [(ticks since RoundState 2, condition, controller)]
 'ta':[(20,'roundno=1','LifeSet|600'),(20,'roundno=1','PowerSet|800'),(120,'roundno=1','LifeSet|0')],
 'tb':[(20,'roundno=2','LifeSet|700'),(120,'roundno=3','LifeSet|0')],
 'tc':[],
 'td':[(20,'roundno=1','LifeSet|400'),(20,'roundno=1','PowerSet|1500'),(120,'roundno=2','LifeSet|0')],
 'te':[(120,'roundno=3','LifeSet|0')],
 'tf':[(120,'roundno=4','LifeSet|0')],
}
if os.environ.get('RULES'): exec(open(os.environ['RULES']).read())
EXPRS=os.environ.get('EXPRS','gametime;roundno;roundstate;life;lifemax;power;roundsexisted;id;var(1);var(59);fvar(1);teammode=turns;teammode=single;teammode=simul;numpartner;numenemy;matchover;win;stateno;enemy,id;p3name="tb";palno').split(';')
rd=lambda p: open(p,encoding='latin-1',newline='').read()
def wr(p,s): open(p,'w',encoding='latin-1',newline='').write(s)
for d in sys.argv[1:]:
  for n,(name,rules) in enumerate(RULES.items()):
    t=d+'/'+name
    shutil.rmtree(t,ignore_errors=True); shutil.copytree(d+'/kfm',t); os.rename(t+'/kfm.def',t+'/%s.def'%name)
    s=rd(t+'/%s.def'%name)
    s=re.sub(r'(?m)^name = [^\r\n]*','name = "%s"'%name,s); s=re.sub(r'(?m)^displayname = [^\r\n]*','displayname = "%s"'%name.upper(),s); s=re.sub(r'(?m)^intro\.storyboard',';intro.storyboard',s); s=re.sub(r'(?m)^ending\.storyboard',';ending.storyboard',s)
    wr(t+'/%s.def'%name,s)
    o='\r\n[Statedef -2]\r\n\r\n'
    ex=['teamside','%d'%(n+1)]+EXPRS; h=(len(ex)+1)//2; first=1
    for l,part in enumerate((ex[:h],ex[h:])):
      for i in range(0,len(part),6):
        c=part[i:i+6]
        o+='[State -2, clip]\r\ntype = %s\r\ntrigger1 = 1\r\ntext = "%s%s"\r\nparams = %s\r\nignorehitpause = 1\r\n\r\n'%('DisplayToClipboard' if first else 'AppendToClipboard','' if first else ('\\n' if i==0 else ' '),' '.join(['%d']*len(c)),', '.join(c)); first=0
    # var(1), var(59), fvar(1): how many RoundState 2 there were
    o+='[State -2, t]\r\ntype = VarSet\r\ntrigger1 = roundstate != 2\r\nvar(40) = 0\r\nignorehitpause = 1\r\n\r\n[State -2, t]\r\ntype = VarAdd\r\ntrigger1 = roundstate = 2\r\nvar(40) = 1\r\nignorehitpause = 1\r\n\r\n'
    for v in ('var(1)','var(59)','fvar(1)'): o+='[State -2, v]\r\ntype = VarAdd\r\ntrigger1 = var(40) = 1\r\n%s = 1\r\n\r\n'%v
    for ticks,cond,what in rules:
      k,v=what.split('|')
      o+='[State -2, r]\r\ntype = %s\r\ntrigger1 = var(40) = %d && %s\r\n%s\r\nignorehitpause = 1\r\n\r\n'%(k,ticks,cond,v.replace(';','\r\n') if '=' in v else 'value = '+v)
    if os.environ.get('STILL'): o+='[State -2, s]\r\ntype = CtrlSet\r\ntrigger1 = roundstate = 2\r\nvalue = 0\r\nignorehitpause = 1\r\n\r\n'   # no control: the computer does nothing
    # TRIGGERS, a file: one condition per line, each sets var(2 + line) while it is true
    if os.environ.get('TRIGGERS'):
      for k,c in enumerate(open(os.environ['TRIGGERS']).read().split('\n')):
        if c: o+='[State -2, w]\r\ntype = VarSet\r\ntrigger1 = 1\r\nvar(%d) = 0\r\nignorehitpause = 1\r\n\r\n[State -2, w]\r\ntype = VarSet\r\ntrigger1 = %s\r\nvar(%d) = 1\r\nignorehitpause = 1\r\n\r\n'%(2+k,c,2+k)
    c=rd(t+'/kfm.cns')
    if os.environ.get('LIFE'): c=re.sub(r'(?m)^life = \d+','life = '+os.environ['LIFE'],c,count=1)   # more life: finer percentages
    for one in os.environ.get('LIVES','').split():   # LIVES="ta=500 tb=800": each one's life
      if one.split('=')[0]==name: c=re.sub(r'(?m)^life = \d+','life = '+one.split('=')[1],c,count=1)
    wr(t+'/kfm.cns',c+o)
