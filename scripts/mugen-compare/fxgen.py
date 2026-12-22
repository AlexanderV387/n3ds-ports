from xpgen3 import *
def hit(t,sp,xy,**k):
    r='[State 5555, h]\ntype = HitDef\ntrigger1 = time = %d\nattr = S,NA\ndamage = 0\nhitflag = MAF\nguardflag =\npausetime = 0,3\nsparkno = %s\nsparkxy = %s\nhitsound = -1\nground.type = High\nground.slidetime = 3\nground.hittime = 6\nground.velocity = 0\nair.velocity = 0,0\n'%(t,sp,xy)
    return r+'\n'
def body(m=1,ex=''):
    X=lambda x,y:'%d,%d'%(x*m,y*m)
    f=head(5555,anim=9200).replace('movetype = I','movetype = A')
    f+=hit(1,9000,X(-20,-60))+hit(15,'S9001',X(0,-90))+hit(30,9002,X(10,-20))
    for i,k in enumerate((dict(),dict(scale='.5,2'),dict(facing=-1))):
        f+=ct('Explod','time = 0',anim='F%d'%(9003+i),space='screen',pos=X(40+30*i,60),bindtime=-1,**k)
    f+=ct('Explod','time = 0',anim='F9006',postype='p1',pos=X(-20,-120),bindtime=-1)
    f+=ct('Explod','time = 0',anim='9007',postype='p1',pos=X(20,-120),bindtime=-1)
    f+=ct('GameMakeAnim','time = 0',value=9008,pos=X(50,-130))
    f+=ct('GameMakeAnim','time = 0',value=9009,pos=X(80,-130),under=0)
    return f
save('fc',body())
save('fd',';;lc 640,480\n'+body(2))
save('fe',';;lc 640,480\n;;ver 1.0\n'+body(2))
f=head(5555)+ct('SuperPause','time = 1',time=20,anim=9010,pos='30,-110',sound=-1,darken=0,movetime=0)
save('ff',f); save('fg',';;lc 640,480\n'+f.replace('30,-110','60,-220'))
f=head(5555,anim=9200).replace('movetype = I','movetype = A')+ct('PosAdd','time = 0',x=170)+ct('Turn','time = 0')+hit(2,9000,'-20,-60')+hit(16,'S9201','0,-90')+ct('GameMakeAnim','time = 0',value=9008,pos='50,-130')
save('fh',f)
sp=lambda t,tm,an,**k: ct('SuperPause','time = %d'%t,time=tm,anim=an,pos=k.pop('pos','30,-110'),sound=-1,darken=0,**k)
save('fi',head(5555)+sp(1,5,9010)+sp(9,20,'S9201',pos='60,-110')+ex(9000,"time = 0",postype='p1',pos='0,-60') if False else head(5555)+sp(1,5,9010)+sp(9,20,'S9201',pos='60,-110'))
save('fj',head(5555)+sp(1,20,9011,movetime=20)+sp(6,20,9012,pos='60,-110'))
save('fk',head(5555)+sp(1,3,'S9000')+ct('PosAdd','time = 8',x=30)+ct('RemoveExplod','time = 12')+sp(14,3,'S9005',pos='60,-110')
 +ct('Explod','numexplod > 0',id=77,anim=9001,postype='p1',pos='0,-130',removetime=1)+sp(20,3,'S9006',pos='90,-90')+ct('Turn','time = 24')+ct('ChangeState','time = 28',value=0))
