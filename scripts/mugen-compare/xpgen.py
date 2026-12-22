#!/usr/bin/env python3
"""Writes the explod batteries' states (S/xp/*.cns)."""
S='/tmp/claude-0/s/542574617194/scratchpad/xp/'
def st(blocks,physics='N',end=60,extra=''):
    o='[Statedef 5555]\ntype = S\nmovetype = I\nphysics = %s\nanim = 0\nvelset = 0,0\n%s\n'%(physics,extra)
    for i,b in enumerate(blocks):
        o+='[State 5555, %d]\n'%i+'\n'.join(x.strip() for x in b.split(';'))+'\n'
    return o+'[State 5555, end]\ntype = ChangeState\ntrigger1 = time = %d\nvalue = 0\nctrl = 1\n'%end
def ex(c,s,t='time = 0'): return 'type = Explod;trigger1 = %s;anim = %d;'%(t,9000+c)+s
def w(n,*a,**k): open(S+n+'.cns','w').write(st(*a,**k))
MOVE='type = PosAdd;trigger1 = time > 5 && time < 25;x = 2;y = -1'
# e2: P1 facing left
w('e2',['type = Turn;trigger1 = time = 0',
 ex(0,'postype = p1;pos = 10,-120;removetime = 30'), ex(2,'postype = front;pos = 30,60;removetime = 30'), ex(3,'postype = back;pos = -30,60;removetime = 30'),
 ex(4,'postype = left;pos = 60,70;removetime = 30'), ex(5,'postype = right;pos = -60,70;removetime = 30'), ex(6,'postype = p1;pos = 40,-130;facing = -1;removetime = 30'),
 ex(7,'space = screen;pos = 160,60;vel = 1,0;removetime = 30'), ex(8,'space = stage;pos = 0,-100;angle = 30;vel = 1,0;removetime = 30'),
 ex(9,'postype = front;pos = 30,50;vel = 1,0;facing = -1;removetime = 30'), ex(10,'postype = back;pos = -30,50;vel = 1,0;removetime = 30'),
 ex(11,'postype = left;pos = 100,50;vel = 1,0;facing = -1;removetime = 30'), ex(12,'postype = p1;pos = 20,-40;angle = 30;removetime = 30'),
 ex(13,'postype = p1;pos = 20,-70;angle = 30;facing = -1;removetime = 30'), ex(14,'postype = p1;pos = 60,-20;angle = 30;vfacing = -1;removetime = 30'),MOVE])
# e3: lives and changes
w('e3',[ex(0,'postype = p1;pos = 10,-120;removetime = 1'), ex(1,'postype = p1;pos = 10,-120;removetime = 2;'), 'type = Explod;trigger1 = time = 0;anim = 9100;postype = p2;pos = 10,-120;removetime = -2',
 ex(3,'id = 3;postype = p1;pos = 60,-120;removetime = -1'), 'type = RemoveExplod;trigger1 = time = 10;id = 3',
 ex(4,'id = 4;postype = p1;pos = 60,-105;removetime = 20'), 'type = ModifyExplod;trigger1 = time = 5;id = 4;pos = 70,-100',
 ex(5,'id = 5;postype = p1;pos = 90,-105;removetime = 20'), 'type = ModifyExplod;trigger1 = time = 5;id = 5;vel = 1,0',
 ex(6,'id = 6;postype = p1;pos = 10,-90;removetime = 20'), 'type = ModifyExplod;trigger1 = time = 5;id = 6;scale = 2,2;angle = 45',
 ex(7,'id = 7;postype = p1;pos = 60,-85;removetime = 10'), 'type = ModifyExplod;trigger1 = time = 5;id = 7;removetime = 20',
 ex(8,'id = 8;postype = p1;pos = -20,-20;removetime = 30'), 'type = ExplodBindTime;trigger1 = time = 10;id = 8;time = 8',
 ex(9,'id = 9;postype = p1;pos = 60,-60;removetime = 30;bindtime = 10;vel = 1,0'),
 ex(10,'id = 10;postype = p1;pos = 60,-45;removetime = 30;bindtime = 1;vel = 1,0'),
 ex(11,'id = 11;postype = p1;pos = 60,-30;removetime = 30;vel = 0,-1;accel = .1,.1'),
 ex(12,'id = 12;postype = p1;pos = 110,-120;removetime = 15'), 'type = ModifyExplod;trigger1 = time = 5;id = 12;anim = 9013',
 ex(14,'id = 14;postype = p1;pos = 110,-30;removetime = 30;bindtime = 5'), 'type = ModifyExplod;trigger1 = time = 5;id = 14;facing = -1',MOVE])
# e4: a super pause and a pause
def pz(p): return [ex(0,'postype = p1;pos = 10,-120;vel = 1,0;removetime = 30'), ex(1,'postype = p1;pos = 10,-105;vel = 1,0;removetime = 30;supermovetime = 8;pausemovetime = 8'),
 ex(2,'postype = p1;pos = 10,-90;vel = 1,0;removetime = 30;supermovetime = 999;pausemovetime = 999'), ex(3,'postype = p1;pos = 60,-75;vel = 1,0;removetime = 30;supermove = 1'), ex(4,'postype = p1;pos = 60,-60;removetime = 10','time = 5'),
 ex(5,'postype = p1;pos = 60,-45;removetime = 10;supermovetime = 5;pausemovetime = 5','time = 5'), ex(6,'postype = p1;pos = 90,-45;removetime = 10','time = 7'), p, 'type = PosAdd;trigger1 = time > 2;x = 1']
w('e4',pz('type = SuperPause;trigger1 = time = 5;time = 15;movetime = 5;darken = 0;anim = -1'))
w('e5',pz('type = Pause;trigger1 = time = 5;time = 15;movetime = 5'))
# e6: turns in depth, sizes
w('e6',[ex(0,'postype = p1;pos = 10,-120;yangle = 60;removetime = 20'), ex(1,'postype = p1;pos = 50,-120;xangle = 60;removetime = 20'), ex(2,'postype = p1;pos = 90,-120;angle = -45;scale = 2,1;removetime = 20'),
 ex(3,'postype = p1;pos = 10,-90;angle = 45;scale = 1,3;facing = -1;removetime = 20'), ex(4,'postype = p1;pos = 60,-90;scale = 0.5;removetime = 20'), ex(5,'postype = p1;pos = 10,-50;scale = -1,1;removetime = 20'),
 ex(6,'postype = p1;pos = 60,-50;yangle = 180;removetime = 20'), ex(7,'postype = p1;pos = 10.6,-30.6;removetime = 20'), ex(8,'postype = p1;pos = 60,-30;yangle = 60;angle = 45;scale = 2,2;removetime = 20'),
 ex(9,'postype = p1;pos = 110,-60;xangle = 45;yangle = 45;scale = 2,2;removetime = 20')],end=30)

def mod(i,s,t=5): return 'type = ModifyExplod;trigger1 = time = %d;id = %d;'%(t,i)+s
# e7: ModifyExplod with postype
w('e7',[ex(0,'id=10;postype = p1;pos = 10,-120;removetime = 25'),mod(10,'postype = p1;pos = 20,-110'),
 ex(1,'id=1;postype = p1;pos = 50,-120;removetime = 25'),mod(1,'postype = p1;vel = 1,0'),
 ex(2,'id=2;postype = p1;pos = 10,-90;removetime = 25'),mod(2,'postype = p1;facing = -1'),
 ex(3,'id=3;postype = p1;pos = 50,-90;removetime = 25'),mod(3,'postype = p1;anim = 9012'),
 ex(4,'id=4;postype = p1;pos = 10,-60;removetime = 25'),mod(4,'postype = left;pos = 20,60'),
 ex(5,'id=5;postype = p1;pos = 50,-60;removetime = 25;vel = 1,0'),mod(5,'postype = p1;pos = 60,-50'),
 ex(6,'id=6;postype = p1;pos = 10,-30;removetime = 25;vel = 1,0'),mod(6,'pos = 60,-50;removetime = 15'),
 ex(7,'id=7;postype = p1;pos = 90,-30;removetime = 25'),mod(7,'postype = p1'),
 ex(8,'id=8;postype = p1;pos = 90,-60;removetime = 25'),mod(8,'postype = p1;pos = 100,-70;bindtime = 5'),
 ex(9,'id=9;postype = p1;pos = 90,-90;removetime = 25'),mod(9,'bindtime = 5'),
 ex(10,'id=100;postype = p1;pos = 90,-120;removetime = 25'),mod(100,'postype = p2'),
 ex(11,'id=11;postype = p1;pos = 120,-120;removetime = 25'),mod(11,'postype = right;space = screen;pos = -60,100'),
 ex(13,'id=13;postype = left;pos = 60,120;removetime = 25'),mod(13,'pos = 60,130'),
 ex(14,'id=14;postype = left;pos = 60,140;removetime = 25'),mod(14,'postype = left;pos = 60,150'),MOVE])
# e8: space against postype; P1 turned while bound; what is left out
w('e8',[ex(0,'space = screen;postype = p1;pos = 10,-120;removetime = 30'),ex(1,'space = screen;postype = p2;pos = 10,-120;removetime = 30'),
 ex(2,'space = stage;postype = left;pos = 40,60;removetime = 30'),ex(3,'space = stage;postype = right;pos = -40,60;removetime = 30'),
 ex(4,'space = stage;postype = front;pos = -40,80;removetime = 30'),ex(5,'space = stage;postype = back;pos = 40,80;removetime = 30'),
 ex(6,'space = stage;postype = none;pos = 20,-110;removetime = 30'),ex(7,'postype = none;pos = 50,-110;removetime = 30'),
 ex(8,'space = screen;postype = none;pos = 150,60;removetime = 30'),ex(9,'postype = p1;pos = 20,-40;bindtime = -1;removetime = 30'),
 ex(10,'postype = p1;pos = 20,-60;bindtime = 10;accel = .1,0;removetime = 30'),ex(11,'postype = p1;pos = 20,-80;bindtime = 0;vel = 1,0;removetime = 30'),
 ex(12,'postype = left;pos = 100,60;bindtime = 5;vel = 0,1;removetime = 30'),ex(13,'postype = p1;pos = 60,-20;removetime = 0'),
 ex(14,'postype = left;pos = 20,120;vel = .5,.5;removetime = 30'),'type = Turn;trigger1 = time = 15',MOVE])
# ea: which is drawn over which
w('ea',[ex(0,'postype = p1;pos = 0,-50;sprpriority = 0;removetime = 20;scale = 4,2'),ex(1,'postype = p1;pos = 0,-20;sprpriority = 1;removetime = 20;scale = 4,2'),
 ex(2,'postype = p1;pos = 0,-80;sprpriority = -1;removetime = 20;scale = 4,2'),ex(3,'postype = p1;pos = 0,-100;sprpriority = 2;removetime = 20;scale = 4,2'),
 ex(4,'postype = p2;pos = 0,-50;sprpriority = 0;removetime = 20;scale = 4,2'),ex(5,'postype = p2;pos = 0,-20;sprpriority = 1;removetime = 20;scale = 4,2'),
 ex(6,'postype = p1;pos = 80,-100;removetime = 5'),ex(7,'postype = p1;pos = 84,-98;removetime = 20'),ex(8,'postype = p1;pos = 88,-96;removetime = 20'),
 ex(9,'postype = p1;pos = 82,-94;removetime = 12','time = 8'),ex(10,'postype = p1;pos = 80,-40;removetime = 20;sprpriority = 0;ontop = 1'),ex(11,'postype = p1;pos = 84,-38;removetime = 20;sprpriority = 0;ontop = 1'),
 ex(12,'postype = p2;pos = 0,-80;sprpriority = -1;removetime = 20;scale = 4,2'),ex(13,'postype = p2;pos = 0,-100;sprpriority = 2;removetime = 20;scale = 4,2'),'type = SprPriority;trigger1 = time = 14;value = 2'])
# e9: hits
HIT='type = HitDef;trigger1 = time = 3;attr = S,NA;damage = 1;animtype = light;pausetime = 12,12;sparkno = S9200;sparkxy = -10,-70;hitsound = -1;guardsound = -1;ground.type = high;ground.slidetime = 5;ground.hittime = 10;ground.velocity = -4;guardflag = MA'
w('e9',['type = ChangeAnim;trigger1 = time = 0;value = 9200',HIT.replace('S9200','S9201'),
 ex(6,'postype = p1;pos = 10,-120;vel = 1,0;removetime = 25'),ex(7,'postype = p1;pos = 10,-105;vel = 1,0;removetime = 25;ignorehitpause = 0'),ex(8,'postype = p1;pos = 10,-150;vel = 1,0;removetime = 25;ignorehitpause = 1')],end=60)
P2='trigger1 = teamside = 2 && (enemy, stateno = 5555) && (enemy, time = 1)'
P2P='trigger1 = teamside = 2 && (enemy, stateno = 5555) && (enemy, time = 1);persistent = 1'
def p2x(c,s): return '[State -2, x%d]\ntype = Explod\n%s\nanim = %d\nsprpriority = 10\n'%(c,P2,9000+c)+'\n'.join(x.strip() for x in s.split(';'))+'\n'
open(S+'e9.cns','a').write(';;-2\n'+p2x(10,'postype = p1;pos = 10,-120;removetime = 30;removeongethit = 1')+p2x(11,'postype = p1;pos = 10,-105;removetime = 30;removeongethit = 0;vel = 1,0')+p2x(12,'postype = p1;pos = 10,-150;vel = 1,0;removetime = 30;ignorehitpause = 0'))

w('eA',['type = ChangeAnim;trigger1 = time = 0;value = 9200',HIT.replace('S9200','S9201'),
 ex(6,'postype = p1;pos = 10,-120;vel = 1,0;removetime = 25'),ex(7,'postype = p1;pos = 10,-105;vel = 1,0;removetime = 25;ignorehitpause = 0'),ex(8,'postype = p1;pos = 10,-150;vel = 1,0;removetime = 25;ignorehitpause = 1'),
 ex(9,'postype = p1;pos = 60,-150;vel = 1,0;removetime = 25;ignorehitpause = 1','time = 3')],end=60)
t=open(S+'eA.cns').read().replace('movetype = I','movetype = A',1)
t+=';;-2\n'+p2x(10,'postype = p1;pos = 10,-120;removetime = 30;removeongethit = 1')+p2x(11,'postype = p1;pos = 10,-105;removetime = 30;removeongethit = 0;vel = 1,0')+p2x(12,'postype = p1;pos = 10,-150;vel = 1,0;removetime = 30;ignorehitpause = 0')
open(S+'eA.cns','w').write(t)
# eb: space = stage with the screen's postypes, facing of each, P1 facing left and moving
w('eb',['type = Turn;trigger1 = time = 0',ex(0,'postype = back;pos = 30,60;vel = -1,0;removetime = 30'),ex(1,'postype = front;pos = 30,60;vel = 1,0;removetime = 30'),
 ex(2,'space = stage;postype = left;pos = 40,-100;vel = 1,0;removetime = 30'),ex(3,'space = stage;postype = right;pos = -40,-100;removetime = 30'),
 ex(4,'space = stage;postype = front;pos = 40,-80;vel = 1,0;removetime = 30'),ex(5,'space = stage;postype = back;pos = 40,-80;vel = 1,0;removetime = 30'),
 ex(6,'space = screen;postype = front;pos = 40,90;removetime = 30'),ex(7,'space = screen;postype = back;pos = 40,90;removetime = 30'),
 ex(8,'space = screen;postype = p1;pos = 10,-60;vel = 1,0;bindtime = 10;removetime = 30'),ex(9,'postype = p2;pos = 20,-130;vel = 1,0;facing = -1;removetime = 30'),
 ex(10,'space = stage;postype = none;facing = -1;pos = 0,-130;vel = 1,0;bindtime = 5;removetime = 30'),
 ex(11,'postype = p1;pos = 20,-120;facing = -1;angle = 30;vfacing = -1;removetime = 30'),ex(12,'postype = p1;pos = 60,-40;facing = -1;yangle = 60;angle = 30;removetime = 30'),MOVE])
# ec: AngleDraw and the AIR's own angles
def ad(c,t0,s): return 'type = ChangeAnim;trigger1 = time = %d;value = %d'%(t0,9000+c),'type = AngleDraw;trigger1 = time >= %d && time < %d;%s'%(t0,t0+5,s)
b=[]
for q in (ad(0,0,'value = 30'),ad(1,5,'value = 30;scale = 2,1'),('type = Turn;trigger1 = time = 10',),ad(2,10,'value = 30'),ad(3,15,'value = 30;scale = 2,1')): b+=list(q)
b+=[ex(4,'postype = p1;pos = 10,-120;removetime = 20').replace('9004','9304'),ex(5,'postype = p1;pos = 50,-120;facing = -1;removetime = 20').replace('9005','9305'),
 ex(6,'postype = p1;pos = 90,-120;vfacing = -1;removetime = 20').replace('9006','9306'),ex(7,'postype = p1;pos = 10,-80;scale = 1,2;removetime = 20').replace('9007','9307'),
 ex(8,'postype = p1;pos = 50,-80;angle = 30;removetime = 20').replace('9008','9308'),ex(9,'postype = p1;pos = 90,-80;scale = 1,2;angle = 30;removetime = 20').replace('9009','9309'),
 ex(10,'postype = p1;pos = 10,-40;removetime = 20').replace('9010','9310'),ex(11,'postype = p1;pos = 50,-40;facing = -1;removetime = 20').replace('9011','9311'),ex(12,'postype = p1;pos = 90,-40;scale = 2,1;removetime = 20').replace('9012','9312')]
w('ec',b,end=22)
