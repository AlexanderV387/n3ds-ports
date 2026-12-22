# rs.py LOG...: the frames RoundState/RoundNo change at, in simfight2 logs
import re,sys
for f in sys.argv[1:]:
    last=None;out=[]
    for l in open(f,errors='replace'):
        m=re.search(r'frame (\d+).*\[ctrl\] = (\d).*\[roundstate\] = (\d+).*\[life\] = (-?\d+).*\[enemy,life\] = (-?\d+).*\[roundno\] = (\d+)',l)
        if m and (m[3],m[6])!=last: last=(m[3],m[6]); out.append(f"f{m[1]} r{m[6]}:s{m[3]}({m[4]}/{m[5]})")
    print(f.split('/')[-1],' '.join(out))
