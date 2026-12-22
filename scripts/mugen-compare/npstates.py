"""adds to zshake the hits without shake: 1997 (0,0), 1998 (0,8), 1999 (8,0), 1989 (0,0, into the air)"""
S='/tmp/claude-0/s/542574617194/scratchpad'
p=S+'/run/assets/chars/zshake/kfm.cns'; s=open(p,encoding='latin-1',newline='').read()
G='ground.type = High\nground.velocity = -5\nground.hittime = 12\nground.slidetime = 6\n'
for n,pt,ex in ((1997,'0,0',G),(1998,'0,8',G),(1999,'8,0',G),(1989,'0,0','ground.type = Trip\nground.velocity = -3,-6\nfall = 1\nyaccel = .4\n')):
    if '[Statedef %d]'%n in s: continue
    s=s.rstrip()+'\n\n[Statedef %d]\ntype = S\nmovetype = A\nphysics = S\nanim = 200\nctrl = 0\nvelset = 0,0\n\n[State 0, hit]\ntype = HitDef\ntrigger1 = Time = 0\nattr = S, NA\ndamage = 10\nanimtype = Light\nhitflag = MAF\nguardflag =\npausetime = %s\nsparkno = -1\n%s\n[State 0, end]\ntype = ChangeState\ntrigger1 = AnimTime = 0\nvalue = 0\nctrl = 1\n'%(n,pt,ex)
open(p,'w',encoding='latin-1',newline='').write(s+'\n')
