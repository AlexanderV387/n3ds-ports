# make.py ROOT...: t_ky, Kyouki going into his 8900 at once each round, with a clipboard of the round's end
import os,shutil,sys
S='/tmp/claude-0/s/542574617194/scratchpad'
for r in sys.argv[1:]:
    d=r+'/t_ky'; shutil.rmtree(d,ignore_errors=True); shutil.copytree(S+'/run/assets/chars/New_Kyouki',d); os.rename(d+'/New_Kyouki.def',d+'/t_ky.def')
    p=d+'/state/-3.cns'; s=open(p,encoding='latin1',newline='').read(); i=s.lower().index('[statedef -3]'); i=s.index('\n',i)+1
    a='''
[State -3, tclip]
type = DisplayToClipboard
trigger1 = !ishelper && teamside = 1
text = "GT %d RS %d ME %d T %d EN %d T %d"
params = gametime,roundstate,stateno,time,(enemy,stateno),(enemy,time)
ignorehitpause = 1

[State -3, tpos]
type = PosAdd
trigger1 = !ishelper && teamside = 1 && roundstate = 2 && stateno = 0 && ctrl && (enemy,life = enemy,lifemax)
x = (p2dist x) - 40

[State -3, tgo]
type = ChangeState
trigger1 = !ishelper && teamside = 1 && roundstate = 2 && stateno = 0 && ctrl && (enemy,life = enemy,lifemax)
value = 8900
ctrl = 0

'''.replace('\n','\r\n')
    open(p,'w',encoding='latin1',newline='').write(s[:i]+a+s[i:])
