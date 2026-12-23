import re,subprocess,sys,glob
S='/tmp/claude-0/s/542574617194/scratchpad'
for l in sorted(open(S+'/fail/done.txt')):
    n,_,x,_,fr=l.split()
    if x=='0': continue
    L=[q for q in open('%s/fail/%s.txt'%(S,n),errors='replace') if q.startswith('n3dssim: request')]
    q=L[-1]; m=re.match(r'n3dssim: request (\d+) of (\d+) bytes([^:]*):(.*)',q)
    ad=[int(a,16) for a in m[4].split()]
    o=subprocess.run(['addr2line','-Cfsie',S+'/sim_camp']+[hex(a-0x555555554000-1) for a in ad if a<0x600000000000],capture_output=True,text=True).stdout.split('\n')
    print(n,'exit',x,'frames',fr,'fatal #%s %s bytes'%(m[1],m[2]),' < '.join(dict.fromkeys(o[i].split('(')[0].split('::')[-1]+'@'+o[i+1].split(' ')[0] for i in range(0,len(o)-1,2) if 'memoryhandler' not in o[i+1] and 'new_alloc' not in o[i+1] and 'stl_' not in o[i+1]))[:420])
