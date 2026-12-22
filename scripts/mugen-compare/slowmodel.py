import sys,itertools
def gaps(S,first=5,b=(0.5,0.3,0.1),incl=(0,0,1)):
    out=[1];k=1;c=1;f=1;last=1
    def lev(k):
        r=S-k
        if k>=S: return (1,1)
        n=1 if k<=first else 2
        for i,(x,e) in enumerate(zip(b,incl)):
            if r<x*S-1e-6 or (e and r<=x*S+1e-6): n=max(n,3+i)
        return (n,6)
    L=lev(k)
    while k<S+15 and f<2000:
        f+=1;c+=1
        if c*L[0]//L[1]!=(c-1)*L[0]//L[1]:
            k+=1;out.append(f-last);last=f
            N=lev(k)
            if N!=L: L=N;c=1
    return out
if __name__=='__main__':
    for S in map(int,sys.argv[1:]): print(S,*gaps(S))
