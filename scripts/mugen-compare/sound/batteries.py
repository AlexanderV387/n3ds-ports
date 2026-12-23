# the sounds' batteries: controllers at ticks of state 5555 (P1); 5560 its helper's, 5570 player 2's
def ctl(state,t,trig,kv):
    r='[State %d, c]\ntype = %s\n'%(state,t)+'trigger1 = %s\n'%trig
    return r+''.join('%s = %s\n'%(k,v) for k,v in kv.items())+'\n'
def parse(state,ev):
    o=''
    for tick,what in ev:
        name,*args=what.split(';'); kv=dict(a.strip().split('=',1) for a in args)
        o+=ctl(state,name.strip(),'time = %s'%tick if isinstance(tick,int) else str(tick),kv)
    return o
HEAD='[Statedef %d]\ntype = S\nmovetype = %s\nphysics = N\nanim = 0\nctrl = 0\nvelset = 0,0\n\n[State 5555, n]\ntype = Null\ntrigger1 = 0\n\n'
WAIT=20   # the announcer over
def bat(p1,helper=(),p2=(),p2go=(),extra='',**k):
    late=lambda l:[(t+WAIT if isinstance(t,int) else t,w) for t,w in l]
    p1,helper,p2=late(p1),helper,late(p2)
    end=max([t for t,_ in p1 if isinstance(t,int)]+[0])+60
    c=HEAD%(5555,k.pop('mt','I'))+ctl(5555,'PosSet','time = 0',{'x':'0','y':'0'})+parse(5555,p1)
    c+=HEAD%(5560,'I')+parse(5560,helper)
    c+=HEAD%(5570,'I')+ctl(5570,'PosSet','time = 0',{'x':k.pop('p2x','60'),'y':k.pop('p2y','0')})+parse(5570,p2)
    go=''
    go+='[State -3, go]\ntype = VarAdd\ntrigger1 = !ishelper && roundstate = 2 && var(30) < 9999\nv = 30\nvalue = 1\n\n'
    for side,st in ((1,5555),(2,5570)): go+='[State -3, go]\ntype = ChangeState\ntrigger1 = !ishelper && roundstate = 2 && var(30) = 100 && teamside = %d\nvalue = %d\n\n'%(side,st)
    for t,w in p2go: go+=parse(-3,[('!ishelper && teamside = 2 && roundstate = 2 && var(30) = %d'%(100+WAIT+10+t),w)])
    return dict(cns=c+extra,go=go,ticks=end,**k)
def P(v='100,0',**k): return 'PlaySnd;value=%s'%v+''.join(';%s=%s'%x for x in k.items())
B={}
G=40
def slots(l,**k):
    ev=[]
    for i,s in enumerate(l):
        for dt,w in (s if isinstance(s,list) else [(0,s)]): ev.append((10+G*i+dt,w))
    return bat(ev,gap=G,slots=l,t0=10+WAIT,at=[10+WAIT+G*i for i in range(len(l))],**k)
B['s1']=slots([P(),P(volumescale=50),P(volumescale=25),P(volumescale=200),P(volume=-50),P(volume=100),P(volumescale=0),P(freqmul=2),P(freqmul=.5),
 P(pan=60),P(pan=120),P(pan=160),P(pan=240),P(pan=-60),P(pan=-120),P(abspan=60),P(abspan=160),P(abspan=-160)])
X=lambda x:(-5,'PosSet;x=%d'%x)
B['s2']=slots([[X(-70),(0,P())],[X(70),(0,P())],[X(-140),(0,P())],[X(140),(0,P())],[X(100),(0,P(pan=-100))],[X(100),(0,P(abspan=60))],
 [X(0),(-4,'Turn'),(0,P(pan=60))],[X(0),(0,P(abspan=60))],[X(0),(-4,'Turn'),(0,P(pan=60))],
 [X(-140),(0,P(channel=2)),(10,'PosSet;x=140')],[X(0),(0,P(channel=2)),(10,'SndPan;channel=2;pan=120')],[X(0),(0,P(channel=2)),(10,'SndPan;channel=2;abspan=-120')],
 [X(0),(0,P()),(10,'SndPan;channel=-1;pan=120')]])
G=50
B['s3']=slots([[(0,P(channel=2)),(10,P('100,1',channel=2))],[(0,P(channel=2)),(10,P('100,1',channel=2,lowpriority=1))],[(0,P(channel=2,lowpriority=1)),(10,P('100,1',channel=2))],
 [(0,P(channel=0)),(10,P('100,1',channel=0))],[(0,P(channel=0)),(10,P('100,1',channel=0,lowpriority=1))],[(0,P()),(10,P('100,1'))],[(0,P()),(5,P())],
 [(0,P(channel=2)),(10,'StopSnd;channel=2')],[(0,P()),(10,'StopSnd;channel=2')],[(0,P()),(10,'StopSnd;channel=-1')],[(0,P(channel=2)),(10,'StopSnd;channel=-1')],
 [(0,P(channel=2,loop=1)),(40,'StopSnd;channel=2')],[(0,P(channel=10)),(5,P('100,1',channel=2))],[(0,P(channel=40)),(5,P('100,1',channel=2))],[(0,P(channel=2)),(0,P('100,1',channel=2))],
 [(0,P(loop=1)),(40,'StopSnd;channel=-1')],[(0,P(channel=-2)),(5,P('100,1',channel=-2))],[(0,P(channel=300)),(5,P('100,1',channel=300))]])

B['t1']=slots([P('0,0'),P('0,0'),P('1,0')],snd='kfm'); B['t2']=slots([P(),P(),P()],snd='tail'); B['t3']=slots([P(),P(),P('F5,0')],snd='8')

G=40; UP=dict(p2y='-150')
B['c1']=slots([[X(x),(0,P())] for x in (0,20,30,40,50,60,80,100,120,150,200,-20,-40,-60,-100,-150)],**UP)
C2=P('100,1',channel=2)
B['c2']=slots([[X(0),(0,P(channel=2)),(8,'SndPan;channel=2;pan=%d'%p)] for p in (20,40,80,160,240,400,-80)]+
 [[X(100),(-4,'Turn'),(0,P(channel=2)),(8,'SndPan;channel=2;pan=80')],[X(100),(-4,'Turn'),(0,P(channel=2)),(8,'SndPan;channel=2;pan=0')],
 [X(100),(0,P(channel=2)),(8,'SndPan;channel=2;pan=-50')],[X(100),(0,P(channel=2)),(8,'SndPan;channel=2;abspan=0')]],**UP)
B['p1']=slots([[X(0),(0,P(pan=p))] for p in (60,120,240,480,-120,-240)]+[[X(0),(0,P(abspan=p))] for p in (60,120,240,480,-240)]+[[X(100),(-4,'Turn'),(0,P(pan=120))],[X(100),(0,P(pan=120))],[X(100),(0,P(pan=0))],[X(100),(0,P(abspan=0))]],**UP)
B['p2']=B['p1']
G=50
SP='SuperPause;time=20;sound=S100,1;anim=-1;pos=0,0;darken=0'

B['h1']=slots([
 [(0,'Helper;stateno=5560;id=7;name="h";pos=0,0;postype=p1'),(5,P(channel=2))],
 [(0,P('100,5',channel=2))],[(0,P('100,0',channel=2))],[(0,P(channel=2))],
 [X(140),(0,SP)],[X(-140),(0,SP)],[X(0),(0,'Null')]],
 helper=[('time = 0',P('100,1',channel=2)),('time = 55',P('100,3',channel=2)),('time = 110','StopSnd;channel=2'),('time = 155',P('100,3',channel=2)),('time = 160','StopSnd;channel=-1'),('time = 252','PosSet;x=-140;y=0'),('time = 302',P('100,3'))],
 p2go=[(5+150,P('100,4',channel=2)),(300,P('100,4'))],**UP)
HD='HitDef;attr=S,NA;hitflag=MAF;pausetime=0,0;ground.hittime=4;ground.velocity=0,0;hitsound=S100,1;sparkno=-1;ground.type=High;animtype=Light;damage=1'
HIT=[(4,'ChangeAnim;value=200'),(6,HD),(20,'ChangeAnim;value=0')]
def at(*x): return [(-6,'PosSet;x=%d;y=0'%x[0])]
G=60
B['h2']=slots([at(0)+HIT,at(100)+HIT,at(-150)+HIT,at(0)+HIT,at(0)+HIT,at(0)+[(0,P('100,2',channel=0))]+HIT],
 p2go=[(-6+60*i,'PosSet;x=%d;y=0'%x) for i,x in enumerate((40,140,-110,40,40,40))]+[(180,P('100,3',channel=0)),(240,P('100,3',channel=2))],mt='A')
G=30
B['v1']=slots([P(),P(volumescale=50),P(volumescale=120),P(volumescale=130),P(channel=0),SP],data='volume = -50'); B['v2']=dict(B['v1'],data='volumescale = 50'); B['v3']=dict(B['v1'],data='volumescale = 150')
G=40

B['e1']=slots([[(i,P('100,%d'%(i%6),channel=i+1)) for i in range(6)],[(i,P('100,%d'%(i%6))) for i in range(6)],[(0,P(channel=1)),(1,P('100,1')),(2,P('100,2')),(3,P('100,3',channel=0)),(4,P('100,4')),(5,P('100,5',channel=1))],[(0,P(channel=1)),(1,P('100,1',channel=2)),(2,P('100,2',channel=3)),(3,P('100,3',channel=4)),(4,P('100,4',channel=5)),(5,P('100,5'))],[(0,P(channel=1)),(1,P('100,1')),(2,P('100,2')),(3,P('100,3')),(4,P('100,4',lowpriority=1)),(5,P('100,5',channel=1))]],**UP)
G=80
B['h3']=slots([[(0,'Helper;stateno=5560;id=7;name="h";pos=0,0;postype=p1')],[(0,P('100,1',channel=2,loop=1)),(10,'ChangeAnim;value=0'),(60,'StopSnd;channel=2')],[(0,P('101,0',channel=0)),(1,P('101,1',channel=2)),(2,P('101,2'))],[(0,'LifeSet;value=0')],[(0,'Null')]],
 helper=[('time = 0',P(channel=2,loop=1)),('time = 20',P('100,3')),('time = 25','DestroySelf'),]
 )

G=50
B['f1']=slots([[(0,P())],[(0,P('F100,0'))],[(0,P('F100,0',channel=3,pan=120))],[(0,'SuperPause;time=20;sound=100,0;anim=-1;pos=0,0;darken=0')],[X(-140),(0,P('F100,0'))],[X(0),(0,P('F100,0',volumescale=50))]],data='volumescale = 50',**UP)
B['h4']=slots([[(0,'Helper;stateno=5560;id=7;name="h";pos=0,0;postype=p1'),(0,P(channel=2,loop=1))],[(0,'LifeSet;value=0')]],helper=[('time = 0',P('100,1',channel=2,loop=1))])

G=50
B['e2']=slots([[(0,P(channel=c)),(5,P('100,1',channel=c))] for c in (15,16,31,32,63,64,127,128,254,255,256)],**UP)
G=60
B['h5']=slots([at(0)+[(o,w.replace('S100,1','100,0')) for o,w in HIT],at(100)+HIT],p2go=[(-6+60*i,'PosSet;x=%d;y=0'%x) for i,x in enumerate((40,140))],mt='A',data='volumescale = 50')

B['h6']=slots([at(0)+HIT,at(0)+[(o,w.replace('damage=1','damage=2000')) for o,w in HIT]],p2go=[(-6+60*i,'PosSet;x=%d;y=0'%x) for i,x in enumerate((40,40))],mt='A',data='volumescale = 50',other=1)
B['h7']=slots([at(0)+[(o,w.replace('damage=1','damage=1;p2stateno=5570')) for o,w in HIT],at(0)+[(0,'Null')]],p2go=[(-6+60*i,'PosSet;x=%d;y=0'%x) for i,x in enumerate((40,40))],p2=[('time = 20',P('100,1'))],mt='A',data='volumescale = 50',other=1)
