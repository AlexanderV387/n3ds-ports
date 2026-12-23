import sys, itertools, numpy as np
sys.path.insert(0,'/tmp/claude-0/s/542574617194/scratchpad/tools'); from corners import *
col=[(255,0,255),(0,255,132),(0,255,255),(132,0,255),(255,132,255),(0,132,255),(132,255,0),(255,0,132),(132,255,255),(0,255,0),(132,132,255),(255,132,132)]
ang=[(0,60,0),(60,0,0),(45,45,0),(0,60,30),(60,0,30),(40,50,20),(0,-60,0),(-60,0,0),(0,0,30),(0,30,0),(-45,45,0),(0,0,0)]
pos=[(80+160*i,100+150*j) for j in range(3) for i in range(4)]
Q={c:corners(x,y) for c,n,x,y in quads('/tmp/claude-0/s/542574617194/scratchpad/xp/ya/m/f1015.png')}
base=np.array([(-32,-32,0),(96,-32,0),(96,96,0),(-32,96,0)],float)
def R(ax,d):
    c,s=np.cos(np.radians(d)),np.sin(np.radians(d))
    return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
def model(i,order,sg,f,cen):
    a=dict(zip('xyz',np.array(ang[i])*sg)); p=base.T
    for o in order: p=R(o,a[o])@p
    x,y,z=p; px,py=pos[i]
    if cen=='axis': k=f/(f+z); return np.c_[px+x*k,py+y*k]
    k=f/(f+z); return np.c_[320+(px+x-320)*k,240+(py+y-240)*k]
def err(i,m):
    q=np.array(Q[(col[i][0]<<16)|(col[i][1]<<8)|col[i][2]],float); w=[]
    inside=(q[:,0]<639)&(q[:,1]<479)
    if not inside.any(): return 0
    return max(np.min(np.hypot(*(m-c).T)) for c in q[inside])
if __name__=='__main__':
    res=[]
    use=[0,1,2,3,4,5,6,7,8,9,10]
    for order in itertools.permutations('xyz'):
        for sg in itertools.product((1,-1),repeat=3):
            for cen in ('axis','screen'):
                for f in (500,1000,1500,2000,3000,1e9):
                    e=[err(i,model(i,order,np.array(sg),f,cen)) for i in use]; res.append((round(sum(e),1),''.join(order),sg,cen,f,[round(v,1) for v in e]))
    res.sort(key=lambda r:r[0])
    for r in res[:8]: print(r)
