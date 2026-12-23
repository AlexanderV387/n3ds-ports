#!/usr/bin/env python3
"""xpchar.py STATES.cns ROOT...: a copy of Kung Fu Man (t_xp) with plain
coloured sprites to follow on the screen: group 7700, image c, 16x8 with its
axis at 4,2 (so flips, turns and sizes can be told), animation 9000+c, for
c in 0..COLOURS-1; and the states of STATES.cns. On x it goes to state 5555."""
import os, re, shutil, struct, sys
S='/tmp/claude-0/s/542574617194/scratchpad'
COLOURS=[(255,0,255),(0,255,132),(0,255,255),(132,0,255),(255,132,255),(0,132,255),(132,255,0),(255,0,132),(132,255,255),(0,255,0),(132,132,255),(255,132,132),(0,132,132),(132,0,132),(255,255,132),(132,255,132)]
def pcx(w,h,colour):
    head=struct.pack('<BBBBHHHHHH',10,5,1,8,0,0,w-1,h-1,72,72)+bytes(48)+struct.pack('<BBHH',0,1,w,1)+bytes(58)
    out=b''
    for y in range(h):
        out+=bytes([0xC0|w,1])
    pal=bytearray(768); pal[3:6]=bytes(colour)
    return head+out+b'\x0c'+bytes(pal)
def sff(src,dst):
    d=bytearray(open(src,'rb').read())
    assert d[:11]==b'ElecbyteSpr' and d[15]==1,'not an SFF v1'
    off=struct.unpack_from('<I',d,24)[0]; n=struct.unpack_from('<I',d,20)[0]; last=None; count=0
    while off and off<len(d) and count<n:
        last=off; count+=1; off=struct.unpack_from('<I',d,off)[0]
    for c,colour in enumerate(COLOURS):
        new=len(d); struct.pack_into('<I',d,last,new)
        body=pcx(16,8,colour)
        d+=struct.pack('<IIhhHHHB',new+32+len(body),len(body),4,2,7700,c,0,0)+bytes(13)+body; last=new
    struct.pack_into('<I',d,20,n+len(COLOURS)); struct.pack_into('<I',d,last,0)
    open(dst,'wb').write(d)
if __name__=='__main__':
    # ';;ver X' in it: its mugenversion
    m=re.search(r'(?m)^;;ver (.*)$',open(sys.argv[1]).read()); ver=m.group(1) if m else '1.1'
    # ';;lc W,H': its localcoord
    m=re.search(r'(?m)^;;lc (.*)$',open(sys.argv[1]).read()); lc=m.group(1) if m else ''
    states,_,common=open(sys.argv[1]).read().partition(';;-2\n')  # what follows goes in Statedef -2
    # over the players unless it says so
    blocks=re.split(r'(?m)^(?=\[)',states)
    states=''.join(b.rstrip('\n')+'\nsprpriority = 10\n' if re.search(r'(?im)^type *= *explod *$',b) and 'sprpriority' not in b else b for b in blocks)
    for root in sys.argv[2:]:
        dst=os.path.join(root,'t_xp')
        if os.path.exists(dst): shutil.rmtree(dst)
        shutil.copytree(S+'/run/assets/chars/kfm',dst)
        sff(dst+'/kfm.sff',dst+'/kfm.sff.new'); os.replace(dst+'/kfm.sff.new',dst+'/kfm.sff')
        with open(dst+'/kfm.air','a') as f:
            for c in range(len(COLOURS)): f.write('\n[Begin Action %d]\n7700,%d, 0,0, -1\n'%(9000+c,c))
            f.write('\n[Begin Action 9100]\n7700,0, 0,0, 5\n7700,1, 0,0, 5\n7700,2, 0,0, 5\n')
            f.write('\n[Begin Action 9200]\nClsn2Default: 1\n Clsn2[0] = -20,-100,20,0\nClsn1: 1\n Clsn1[0] = 0,-90,200,0\n0,0, 0,0, -1\n')
            f.write('\n[Begin Action 9201]\n7700,1, 0,0, 4\n7700,2, 0,0, 4\n7700,3, 0,0, 4\n7700,4, 0,0, 4\n')
            for c in range(4,13): f.write('\n[Begin Action %d]\n7700,%d, 0,0, -1, %s, , %s\n'%(9300+c,c,'H' if c in (10,11) else '','1,1,30' if c==12 else '2,1,30'))
            for c,t in enumerate(('','A','A1','S','AS128D128','AS64D192','AS256D128')): f.write('\n[Begin Action %d]\n7700,4, 0,0, -1, , %s, 4,4,0\n'%(9500+c,t))
            f.write('\n[Begin Action 9400]\n'+''.join('7700,%d, 0,0, 1\n'%c for c in range(16)))
            f.write('\n[Begin Action 9999]\n-1,0, 0,0, -1\n')
        t=open(dst+'/kfm.def').read(); os.remove(dst+'/kfm.def')
        t=re.sub(r'(?im)^mugenversion.*$','' if ver=='none' else 'mugenversion = '+ver,t)
        if lc: t=re.sub(r'(?im)^localcoord.*\n','',t); t=re.sub(r'(?im)^(mugenversion.*)$',lambda m:m.group(1)+'\nlocalcoord = '+lc,t)
        t=re.sub(r'(?im)^st  .*$',lambda m:m.group(0)+'\nst1 = xp.cns',t,count=1)
        open(dst+'/t_xp.def','w').write(t)
        open(dst+'/xp.cns','w').write(states)
        c=open(dst+'/kfm.cmd',encoding='latin-1').read(); m=re.search(r'(?im)^\s*\[\s*statedef',c)
        open(dst+'/kfm.cmd','w',encoding='latin-1').write(c[:m.start()]+'\n[Command]\nname = "xpgo"\ncommand = x\ntime = 1\n\n'+c[m.start():])
        go='\n[Statedef -2]\n\n[State -2, go]\ntype = ChangeState\ntrigger1 = teamside = 1 && roundstate = 2 && command = "xpgo" && stateno != 5555\nvalue = 5555\nctrl = 0\n\n[State -2, stay]\ntype = CtrlSet\ntrigger1 = teamside = 2\nvalue = 0\nignorehitpause = 1\n\n'
        open(dst+'/xp.cns','a').write(go+common)
