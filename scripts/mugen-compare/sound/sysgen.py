# sysgen.py IN OUT: the .snd IN's groups, each sound a tone (.35 s): 500 Hz, all alike
import struct,sys; sys.path.insert(0,'/tmp/claude-0/s/542574617194/scratchpad/sound'); from sndgen import wav,snd
d=open(sys.argv[1],'rb').read(); n,o=struct.unpack('<II',d[16:24]); r=[]
for i in range(n):
    nx,l,g,k=struct.unpack('<IIII',d[o:o+16]); r.append((g,k,wav(980 if len(sys.argv)<4 else float(sys.argv[3]),.35))); o=nx
    if not nx: break
r.append((100,0,wav(700,.35))); print(len(r),[x[:2] for x in r][:12]); snd(sys.argv[2],r)
