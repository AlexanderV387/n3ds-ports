from xpgen3 import *
# the real sparks, a cell each
f=head(5555); L=[0,1,2,3,40,60,61,62,100]
for i,a in enumerate(L):
    k={}
    if i==1: k=dict(facing=-1)
    if i==2: k=dict(scale='.5,.5')
    if i==3: k=dict(vfacing=-1)
    f+=ct('Explod','time = 0',anim='F%d'%a,space='screen',pos='%d,%d'%(40+60*(i%3),70+50*(i//3)),sprpriority=10,**k)
save('fa',f)
# a hit's: state 5555 hits P2, held out of the way of the sparks' picture
f=head(5555,anim=9200).replace('movetype = I','movetype = A')
for i,(t,sp,xy) in enumerate(((1,0,'-20,-60'),(15,1,'0,-90'),(30,'S9201','-40,-30'))):
    f+='[State 5555, h]\ntype = HitDef\ntrigger1 = time = %d\nattr = S,NA\ndamage = 0\nhitflag = MAF\nguardflag =\npausetime = 0,3\nsparkno = %s\nsparkxy = %s\nhitsound = -1\nground.type = High\nground.slidetime = 3\nground.hittime = 6\nground.velocity = 0\nair.velocity = 0,0\n\n'%(t,sp,xy)
save('fb',f)
