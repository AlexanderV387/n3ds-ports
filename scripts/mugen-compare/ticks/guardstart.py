import sys
S='/tmp/claude-0/s/542574617194/scratchpad/'; name=sys.argv[1]
def rd(f,o):
    r=[]
    for l in open(f).read().split('\n')[1 if o==3 else 0:]:
        l=l.split()
        try: r.append((int(l[o]),int(l[o+3]),int(l[o+12]),int(l[o+13]),int(l[o+14]),int(l[o+15])))
        except Exception: pass
    return r
for n,f,o in (('MUGEN',S+'simul/%s.txt'%name,3),('sim',S+'team/c_%s.txt'%name,2)):
    r=rd(f,o); print(n,len(r))
    for i in range(1,len(r)):
        if 120<=r[i][2]<=132 and not 120<=r[i-1][2]<=155:
            print(' ',' '.join('%d/%d:%d,%d'%(b[2],b[3],b[4]-a[4],b[5]-a[5]) for a,b in zip(r[max(i-4,0):i+7],r[max(i-3,1):i+8])))
