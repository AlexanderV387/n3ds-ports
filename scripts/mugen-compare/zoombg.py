"""the stage zoomb: zoom3 with the coloured sprites as backgrounds; battery za"""
import sys,shutil
sys.path.insert(0,'.')
from xpchar import sff,S
from xpgen3 import *
S='/tmp/claude-0/s/542574617194/scratchpad'
b=open(S+'/run/assets/stages/zoom3.def').read().replace('spriteno = 0, 0','spriteno = 0, 1').replace('spr = kfm.sff','spr = zoomb.sff')
def bg(c,x,y,dx,dy,ex=''): return '\n[BG c%d]\ntype = normal\nspriteno = 7700,%d\nlayerno = 1\nstart = %d,%d\ndelta = %s,%s\n%s\n'%(c,c,x,y,dx,dy,ex)
b+=bg(5,-60,60,1,1)+bg(6,-20,60,.5,.5)+bg(7,20,60,0,0)+bg(8,60,60,1,1,'zoomdelta = 0')+bg(9,-60,90,.5,.5,'zoomdelta = .5')+bg(10,-20,90,2,1)+bg(11,20,90,0,0,'zoomdelta = 0')+bg(12,60,90,1,1,'velocity = -1,0')
for r in (S+'/run/assets/stages/',S+'/mugenrun/mugen-1.1b1/stages/'):
    open(r+'zoomb.def','w').write(b); sff(S+'/run/assets/data/fightfx.sff.orig',r+'zoomb.sff')
f=head(5555)+'[State 5555, v]\ntype = VelSet\ntrigger1 = time = 0\nx = -4\ny = -8\n\n[State 5555, g]\ntype = VelAdd\ntrigger1 = time > 0\ny = .4\n\n[State 5555, z]\ntype = VelSet\ntrigger1 = time = 40\nx = 0\ny = 0\n\n'
f+=ct('Explod','time = 0',anim=9000,postype='p2',pos='0,-110',bindtime=-1)
f+=ct('Explod','time = 0',anim=9001,space='screen',pos='160,150',bindtime=-1)
f+=ct('Explod','time = 0',anim=9002,postype='front',pos='-60,170',bindtime=-1)
f+=ct('Explod','time = 0',anim=9003,postype='left',pos='30,190',bindtime=-1)
f+=ct('Explod','time = 0',anim=9004,space='stage',pos='0,-10',bindtime=-1)
save('za',f)
# zb on zoomn (the same without zooming): the Zoom controller, with the camera off the middle; zc: both on zoomb
import re
n=re.sub(r'(?mi)^ *(zoomout|zoomin) *=.*$',r'\1 = 1',b)
for r in (S+'/run/assets/stages/',S+'/mugenrun/mugen-1.1b1/stages/'):
    open(r+'zoomn.def','w').write(n); sff(S+'/run/assets/data/fightfx.sff.orig',r+'zoomb.sff')
i=f.index('type = Explod'); g=f.rstrip()
zoom=ct('Zoom','time >= 10 && time < 20',scale=1.5,pos='0,0')+ct('Zoom','time >= 20 && time < 30',scale=1.5,pos='40,-60')+ct('Zoom','time >= 30 && time < 40',scale=1.5,pos='0,0')
f2=f.replace('x = -4\ny = -8','x = -4\ny = -4').replace('trigger1 = time > 0\ny = .4','trigger1 = time > 0\ny = .2')+zoom
save('zb',f2); save('zc',f2)
zoom=ct('Zoom','time >= 6 && time < 12',scale=2,pos='40,-60')+ct('Zoom','time >= 13 && time < 19',scale=1,pos='40,-60')+ct('Zoom','time >= 20 && time < 26',scale=1.5,pos='20,30')+ct('Zoom','time >= 27 && time < 33',scale=.5,pos='0,0')+ct('Zoom','time >= 34 && time < 40',scale=1.25,pos='-30,-40')
save('zd',f.replace('x = -4\ny = -8','x = 0\ny = 0').replace('trigger1 = time > 0\ny = .4','trigger1 = 0\ny = 0')+zoom)
