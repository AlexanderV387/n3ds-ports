import re,sys
f,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); last=None
for l in open('camp/%s.txt'%f,errors='replace'):
    m=re.match(r'frame (\d+):',l)
    if not m or ': eval' not in l: continue
    n=int(m[1])
    if not a<=n<=b: continue
    v=dict(re.findall(r'\[([^\]]+)\] = (-?\d+)',l)); k=(v['stateno'],v['enemy,stateno'],v['roundstate'])
    if k!=last: print(n,'P1',v['stateno'],'t',v['time'],'an',v['anim'],'x',v['pos x'],v['pos y'],'life',v['life'],'| P2',v['enemy,stateno'],'t',v['enemy,time'],'an',v['enemy,anim'],'x',v['enemy,pos x'],v['enemy,pos y'],'life',v['enemy,life'],'rs',v['roundstate'],'h',v['numhelper'],'e',v['numexplod'])
    last=k
