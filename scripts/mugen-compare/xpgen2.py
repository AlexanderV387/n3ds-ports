#!/usr/bin/env python3
"""Writes the afterimages' batteries (S/xp/f?.cns): helpers in columns, each
going up 8 a tick with an AfterImage of its own."""
S='/tmp/claude-0/s/542574617194/scratchpad/xp/'
def bat(name,conf,anims=None,extra='',end=60,wrap=16):
    n=len(conf); anims=anims or [9400]*n
    o='[Statedef 5555]\ntype = S\nmovetype = I\nphysics = N\nanim = 0\nvelset = 0,0\n'+extra
    for k in range(n):
        o+='[State 5555, h%d]\ntype = Helper\ntrigger1 = time = 0\nid = %d\nstateno = %d\nname = "h%d"\npostype = left\npos = %d,0\nsprpriority = 10\nkeyctrl = 0\nownpal = 1\n'%(k,k,5560+k,k,30+45*k)
    o+='[State 5555, end]\ntype = ChangeState\ntrigger1 = time = 70\nvalue = 0\nctrl = 1\n'
    for k,c in enumerate(conf):
        o+='[Statedef %d]\ntype = A\nmovetype = I\nphysics = N\nanim = %d\nvelset = 0,0\nsprpriority = 10\n[State a, move]\ntype = PosAdd\ntrigger1 = time > 0\ny = -8\n[State a, back]\ntype = PosAdd\ntrigger1 = time > 0 && time %% %d = 0\ny = %d\n'%(5560+k,anims[k],wrap,8*wrap)
        for i,b in enumerate(c): o+='[State a, %d]\n%s\n'%(i,b)
        o+='[State a, end]\ntype = DestroySelf\ntrigger1 = time = %d\n'%end
    open(S+name+'.cns','w').write(o)
def ai(par,trig='time = 0'): return 'type = AfterImage\ntrigger1 = %s\n'%trig+par.replace(';','\n')
if __name__=='__main__':
    L='time = -1;length = 12;timegap = 1;framegap = 1;trans = none;'
    N='palbright = 0,0,0;palcontrast = 256,256,256;paladd = 0,0,0;palmul = 1,1,1;'
    bat('fb',[[ai(L)],[ai(L+N+'palcolor = 0')],[ai(L+N+'palpostbright = 40,20,10')],
      [ai(L+'palbright = 20,40,60;palcontrast = 128,256,300;paladd = 5,6,7;palmul = .9,.8,.7')],
      [ai(L+'palbright = 20,40,60;palcontrast = 128,200,256;paladd = 0,0,0;palmul = 1,1,1;palinvertall = 1;palcolor = 128')],
      [ai(L+'palbright = 10;palcontrast = 256;palpostbright = 5;paladd = 3;palmul = .5')]],anims=[9005]*6)
    # over a coloured ground, each kind of transparency
    G=''.join('[State 5555, g%d]\ntype = Explod\ntrigger1 = time = 0\nanim = %d\npostype = left\npos = 135,%d\nscale = 17,6\nsprpriority = 5\nremovetime = 60\n'%(i,9000+c,y) for i,(c,y) in enumerate(((12,90),(13,140))))
    B='time = -1;length = 12;timegap = 1;framegap = 1;'
    bat('fc',[[ai(B)],[ai(B+'trans = none')],[ai(B+'trans = add')],[ai(B+'trans = add1')],[ai(B+'trans = sub')],[ai(B+N+'trans = addalpha')]],anims=[9005]*6,extra=G)
    G=''.join('[State 5555, g%d]\ntype = Explod\ntrigger1 = time = 0\nanim = %d\npostype = left\npos = 140,%d\nscale = 24,30\nsprpriority = -5\nremovetime = 60\n'%(i,9000+c,y) for i,(c,y) in enumerate(((12,60),)))
    Z='time = -1;length = 12;timegap = 1;framegap = 1;trans = none;palcolor = 0;'+N
    bat('fd',[[ai(B)],[ai(B+'trans = default')],[ai(Z)],[ai(Z)],[ai(Z)],[ai(B+'palinvertall = 1')]],anims=[9005,9005,9003,9006,9009,9005],extra=G)
    def pf(s,t='time = 0'): return 'type = PalFX\ntrigger1 = %s\n'%t+s.replace(';','\n')
    bat('fe',[[pf('time = 30;add = 40,40,40;mul = 128,128,128')],[pf('time = 30;mul = 512,300,100')],[pf('time = 30;color = 0')],
      [pf('time = 30;color = 128;invertall = 1;add = 20,0,-50;mul = 200,200,200')],[pf('time = 30;sinadd = 80,80,80,16')],[pf('time = 5;add = -60,60,0;mul = 256,-1,256')]],anims=[9005]*6)
    bat('ff',[[pf('time = 30;add = 0,0,0;sinadd = 60,-60,30,-8')],[pf('time = 4;mul = 0,0,0'),pf('time = 3;add = 100,0,0','time = 2')],[pf('time = 1;add = 255,255,255','time < 5')],
      [pf('time = -1;add = 50,50,50'),pf('time = 0','time = 6')],[pf('time = 30;add = 200,200,200;mul = 128,128,128')],[pf('time = 30;add = -100,-100,-100;mul = 512,512,512')]],anims=[9005]*6)
