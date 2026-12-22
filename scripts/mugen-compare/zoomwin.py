"""the stage zoomw: zoom3 with coloured tiles seen through window/maskwindow; batteries zw (the camera alone) and zx (and the Zoom controller)"""
import sys
sys.path.insert(0,'.')
from xpchar import sff,S
from xpgen3 import *
import xpchar
# big tiles: thousands of the 16x8 ones are slow
small=xpchar.pcx
def big(w,h,colour):
    import struct
    d=small(60,60,colour); return d
xpchar.pcx=big
S='/tmp/claude-0/s/542574617194/scratchpad'
b=open(S+'/run/assets/stages/zoom3.def').read().replace('spriteno = 0, 0','spriteno = 0, 1').replace('spr = kfm.sff','spr = zoomw.sff')
def bg(c,win,x,y,w,h,ex='',wd='0,0',d='0,0'): return '\n[BG c%d]\ntype = normal\nspriteno = 7700,%d\nlayerno = 1\nstart = 0,0\ntile = 1,1\ndelta = %s\n%s = %d,%d,%d,%d\nwindowdelta = %s\n%s\n'%(c,c,d,win,x,y,x+w,y+h,wd,ex)
M='maskwindow'; W='window'
b+=bg(1,M,-150,60,40,24)+bg(2,M,-100,60,40,24,'','1,1','1,1')+bg(5,W,-50,60,40,24)+bg(6,W,0,60,40,24,'','1,1','1,1')
b+=bg(7,M,50,60,40,24,'zoomdelta = 0')+bg(8,M,100,60,40,24,'zoomdelta = 0','.5,.5')+bg(9,M,-150,110,40,24,'zoomdelta = .5')+bg(10,W,-100,110,40,24,'zoomdelta = 0','1,1')+bg(12,M,-50,110,40,24,'zoomdelta = .5','.5,.5')
for r in (S+'/run/assets/stages/',S+'/mugenrun/mugen-1.1b1/stages/'):
    open(r+'zoomw.def','w').write(b); sff(S+'/run/assets/data/fightfx.sff.orig',r+'zoomw.sff')
f=head(5555)+'[State 5555, v]\ntype = VelSet\ntrigger1 = time = 0\nx = -4\ny = -8\n\n[State 5555, g]\ntype = VelAdd\ntrigger1 = time > 0\ny = .4\n\n[State 5555, z]\ntype = VelSet\ntrigger1 = time = 40\nx = 0\ny = 0\n\n'
save('zw',f)
save('zx',f+ct('Zoom','time >= 10 && time < 20',scale=1.5,pos='0,0')+ct('Zoom','time >= 25 && time < 35',scale=1.5,pos='40,-60'))
# the same picture in a 640x480 stage (zoomw2), and 320x240 with scaled elements (zoomw3); without tiling some
import re
def twice(t):
    def f(m):
        return m.group(1)+' = '+', '.join(str(int(float(v)*2)) if v.strip() else v for v in m.group(2).split(','))
    keys='boundleft|boundright|boundhigh|boundlow|tension|tensionhigh|tensionlow|floortension|p[12]start[xy]|leftbound|rightbound|screenleft|screenright|zoffset|maskwindow|window|start'
    t=re.sub(r'(?mi)^ *('+keys+r') *= *([-\d., ]+?) *(?:;.*)?$',f,t)
    t=re.sub(r'(?mi)^ *(localcoord|xscale|yscale) *=.*\n','',t)
    return re.sub(r'(?mi)^(\[StageInfo\].*)$',r'\1\nlocalcoord = 640,480',t,count=1)
w3=re.sub(r'(?m)^(start = 0,0)$',r'\1\nscalestart = .5,.5',b)
for r in (S+'/run/assets/stages/',S+'/mugenrun/mugen-1.1b1/stages/'):
    open(r+'zoomw2.def','w').write(twice(b)); open(r+'zoomw3.def','w').write(w3)
save('zy',f); save('zz',f)
# rows of tiles with gaps, scaled in each way: zoomw4, and with the stage's xscale/yscale = .5: zoomw5 (batteries ta, tb)
nb=open(S+'/run/assets/stages/zoom3.def').read().replace('spriteno = 0, 0','spriteno = 0, 1').replace('spr = kfm.sff','spr = zoomw.sff')
nb=re.sub(r'(?mi)^ *(zoomout|zoomin) *=.*$',r'\1 = 1',nb)
def row(c,y,ex,d='1,0',tile='1,0',typ='normal'): return '\n[BG r%d]\ntype = %s\nspriteno = 7700,%d\nlayerno = 1\nstart = 0,%d\ndelta = %s\ntile = %s\ntilespacing = 20,10\n%s\n'%(c,typ,c,y,d,tile,ex)
def rows(k): return row(1,60*k,'scalestart = .5,.5')+row(2,95*k,'scalestart = 1.5,.5')+row(5,130*k,'scalestart = .5,.5\nscaledelta = .01,0')+row(6,165*k,'scalestart = .5,.5',tile='3,0')+row(7,200*k,'','.5,0')
for r in (S+'/run/assets/stages/',S+'/mugenrun/mugen-1.1b1/stages/'):
    open(r+'zoomw4.def','w').write(nb+rows(1))
    t=re.sub(r'(?mi)^ *[xy]scale *=.*\n','',nb); open(r+'zoomw5.def','w').write(re.sub(r'(?mi)^(\[StageInfo\].*)$',r'\1\nxscale = .5\nyscale = .5',t,count=1)+rows(1))
for n in ('ta','tb'): save(n,f.replace('y = -8','y = 0').replace('y = .4','y = 0'))
# the stage's xscale, yscale = .5, .75 with everything it could scale: zoomw6 (battery tc); the same without them: zoomw7 (td)
def el(c,x,y,d,ex): return '\n[BG e%d]\ntype = normal\nspriteno = 7700,%d\nlayerno = 1\nstart = %d,%d\ndelta = %s\n%s\n'%(c,c,x,y,d,ex)
E=el(1,40,60,'1,1','id = 1')+el(2,-60,100,'.5,.5','velocity = 1,0')+el(5,0,120,'0,0','sin.x = 40,60,0')+el(6,0,0,'0,0','tile = 1,1\nmaskwindow = -100,100,-20,150')
E+=el(7,0,0,'0,0','tile = 1,1\nwindow = 200,150,300,200')+el(8,60,200,'1,1','scaledelta = .004,.004')+el(9,0,0,'0,0','tile = 1,1\nmaskwindow = -140,60,-110,90\nwindowdelta = 1,1')+el(11,-100,220,'1,1','scalestart = .5,.5\nscaledelta = 0,.004')+el(10,30,40,'1,1','positionlink = 1')
q=re.sub(r'(?mi)^ *[xy]scale *=.*\n','',nb)
for r in (S+'/run/assets/stages/',S+'/mugenrun/mugen-1.1b1/stages/'):
    open(r+'zoomw6.def','w').write(re.sub(r'(?mi)^(\[StageInfo\].*)$',r'\1\nxscale = .5\nyscale = .75',q,count=1)+E); open(r+'zoomw7.def','w').write(q+E)
for n in ('tc','td'): save(n,f.replace('x = -4','x = -8'))
# parallax ones: zoomw8 (te), and with the stage's xscale, yscale: zoomw9 (tf)
def pa(c,x,y,d,ex): return el(c,x,y,d,ex).replace('type = normal','type = parallax')
P=pa(1,0,45,'1,1','width = 60,120')+pa(2,90,45,'.5,1','width = 120,60')+pa(5,-90,45,'.5,1','xscale = 1,2')+pa(6,-60,115,'1,1','width = 60,60\nyscalestart = 50\nyscaledelta = 1')+pa(7,-120,180,'.5,1','tile = 1,0\nwidth = 60,90')+pa(8,60,115,'1,1','width = 30,30\nscalestart = .5,.5')
for r in (S+'/run/assets/stages/',S+'/mugenrun/mugen-1.1b1/stages/'):
    open(r+'zoomw9.def','w').write(re.sub(r'(?mi)^(\[StageInfo\].*)$',r'\1\nxscale = .5\nyscale = .75',q,count=1)+P); open(r+'zoomw8.def','w').write(q+P)
for n in ('te','tf'): save(n,f)
# parallax ones tiled: zoomw10 (tg)
P=pa(1,30,45,'.5,1','xscale = 1,2\ntile = 1,0\ntilespacing = 20,0')+pa(2,30,110,'.5,1','width = 60,90\ntile = 1,0\ntilespacing = 20,0')+pa(5,-50,175,'.5,1','xscale = 2,1')+pa(6,50,175,'.5,1','width = 90,60\ntile = 2,0\ntilespacing = 20,0')
for r in (S+'/run/assets/stages/',S+'/mugenrun/mugen-1.1b1/stages/'): open(r+'zoomw10.def','w').write(q+P)
save('tg',f)
# tiles with their first 10 columns black, to see their steps: zoomw11 (th), zoomw12 (ti)
def marked(w,h,colour):
    import struct
    head=struct.pack('<BBBBHHHHHH',10,5,1,8,0,0,59,59,72,72)+bytes(48)+struct.pack('<BBHH',0,1,60,1)+bytes(58)
    pal=bytearray(768); pal[3:6]=bytes(colour)
    return head+(bytes([0xC0|10,0,0xC0|50,1]))*60+b'\x0c'+bytes(pal)
xpchar.pcx=marked
P1=pa(1,30,45,'.5,1','xscale = 1,2\ntile = 1,0')+pa(2,30,110,'.5,1','width = 60,90\ntile = 1,0\ntilespacing = 20,0')+pa(5,-50,175,'.5,1','width = 90,60\ntile = 2,0')
P2=pa(1,40,45,'.5,1','xscale = 2,1')+pa(2,-50,110,'.5,1','xscale = 1,.5\ntile = 3,1\ntilespacing = 5,0')+pa(5,20,175,'.5,1','width = 90,60\ntile = 1,0\nscalestart = .5,.5')
for r in (S+'/run/assets/stages/',S+'/mugenrun/mugen-1.1b1/stages/'):
    sff(S+'/run/assets/data/fightfx.sff.orig',r+'zoomwt.sff')
    for n,p in ((11,P1),(12,P2)): open(r+'zoomw%d.def'%n,'w').write(q.replace('zoomw.sff','zoomwt.sff')+p)
save('th',f); save('ti',f)
