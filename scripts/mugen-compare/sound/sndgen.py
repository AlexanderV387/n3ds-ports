"""sndgen.py NAME ROOT...: t_snd, Kung Fu Man with pure tones as sounds (100,k: tone k, .35 s; 101,k: 1.5 s; 11,0, 5000,0...
its own ones out), doing battery NAME of batteries.py on its own once the round starts."""
import math,os,re,shutil,struct,sys
S='/tmp/claude-0/s/542574617194/scratchpad'
sys.path.insert(0,S+'/sound')
TAIL=0
FREQ=[500,700,980,1372,1921,2689]
def wav(f,sec,rate=44100,amp=.2):
    n=int(rate*sec); d=b''.join(struct.pack('<h',int(32767*amp*math.sin(2*math.pi*f*i/rate)*min(1,i/88,(n-i)/88))) for i in range(n))
    return b'RIFF'+struct.pack('<I',36+len(d))+b'WAVEfmt '+struct.pack('<IHHIIHH',16,1,1,rate,rate*2,2,16)+b'data'+struct.pack('<I',len(d))+d
def snd(path,items):
    off=512; o=struct.pack('<12sHHII',b'ElecbyteSnd\0',4,0,len(items),512).ljust(512,b'\0')
    for i,(g,k,w) in enumerate(items):
        nx=off+16+len(w); o+=struct.pack('<IIII',nx if i<len(items)-1 or TAIL else 0,len(w),g,k)+w; off=nx
    open(path,'wb').write(o)
if __name__=='__main__':
    import batteries
    b=batteries.B[sys.argv[1]]; TAIL=b.get('snd')=='tail'
    for root in sys.argv[2:]:
        d=root+'/t_snd'; shutil.rmtree(d,ignore_errors=True); shutil.copytree(S+'/run/assets/chars/kfm',d)
        if b.get('snd')=='kfm': shutil.copy(S+'/run/assets/chars/kfm/kfm.snd',d+'/kfm.snd')
        else: snd(d+'/kfm.snd',[(100,k,wav(f,.35)) for k,f in enumerate(FREQ)]+[(101,k,wav(f,1.5)) for k,f in enumerate(FREQ)]+[(11,0,wav(FREQ[5],.35))])
        t=open(d+'/kfm.def').read(); os.remove(d+'/kfm.def')
        t=re.sub(r'(?im)^mugenversion.*$','mugenversion = 1.1',t)
        for k,v in b.get('def',{}).items(): t=re.sub(r'(?im)^(mugenversion.*)$',lambda m:m.group(1)+'\n%s = %s'%(k,v),t)
        t=re.sub(r'(?im)^st  .*$',lambda m:m.group(0)+'\nst1 = snd.cns',t,count=1)
        open(d+'/t_snd.def','w').write(t)
        c=open(d+'/kfm.cns',encoding='latin-1').read(); c=re.sub(r'(?im)^\[Statedef -3\].*$',lambda m:m.group(0)+'\n\n'+b['go'],c,count=1)
        if 'data' in b:
            c=re.sub(r'(?im)^\s*volume(scale)?\s*=.*$','',c); c=re.sub(r'(?im)^\[Data\].*$',lambda m:m.group(0)+'\n'+b['data'],c,count=1)
        open(d+'/kfm.cns','w',encoding='latin-1').write(c)
        open(d+'/snd.cns','w').write(b['cns'])
        if b.get('other'):   # player 2 its own character: 100,1 another tone, twice as quiet
            e=root+'/t_sn2'; shutil.rmtree(e,ignore_errors=True); shutil.copytree(d,e); os.rename(e+'/t_snd.def',e+'/t_sn2.def')
            snd(e+'/kfm.snd',[(100,1,wav(FREQ[4],.35)),(11,0,wav(FREQ[3],.35))])
            c=open(e+'/kfm.cns',encoding='latin-1').read(); open(e+'/kfm.cns','w',encoding='latin-1').write(re.sub(r'(?m)^volumescale.*$','volumescale = 100',c))
