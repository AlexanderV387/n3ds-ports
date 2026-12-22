#!/bin/bash
# teamrun.sh OUT N1 N2 "LIVES" "TICKS" [SECS]: Team VS in MUGEN, ta x N1 against td x N2
# (0: Single, s: Simul), td keeping the Nth of LIVES in round N and ta KOed
# after the Nth of TICKS (td's own KO: a negative one); P2's clipboard read
S=/tmp/claude-0/s/542574617194/scratchpad; T=$S/tools; D=$S/mugenrun/mugen-1.1b1
python3 - "$4" "$5" > $S/team/$1.rules <<'PY'
import sys,os
L=sys.argv[1].split(); K=[int(x) for x in sys.argv[2].split()]
a=[(k,'roundno=%d'%(i+1),'LifeSet|0') for i,k in enumerate(K) if k>0]
d=[(20,'roundno=%d'%(i+1),'LifeSet|'+l) for i,l in enumerate(L) if l!='-']+[(-k,'roundno=%d'%(i+1),'LifeSet|0') for i,k in enumerate(K) if k<0]
print('RULES=',{'ta':a+eval(os.environ.get('AX','[]')),'tb':[],'tc':[],'td':d+eval(os.environ.get('DX','[]')),'te':[],'tf':[]})
PY
RULES=$S/team/$1.rules python3 $T/teamgen.py $D/chars
rep() { for i in $(seq 1 $2); do printf ' 300 %s' $1; done; }
if [ $2 = 0 ]; then a="Up 300 l 600 l"; elif [ $2 = s ]; then a="l 600 l 500 l"; else a="Down$(rep Right $(($2-2))) 300 l 500$(rep l $2 | sed "s,^ 300,,")"; fi
if [ $3 = 0 ]; then b="w 300 r 600 s 300 r"; elif [ $3 = s ]; then b="r 600 s 300 r 500 r"; else b="s$(rep a $(($3-2))) 300 r 600 s 500$(rep r $3 | sed "s,^ 300,,")"; fi
ACT="3000 Down 200 Down 200 Down 200 l 2500 $a 600 $b 1000 Right 500 l ${W:-3500} ctrl+d ${6:-40}000" STEP=${STEP:-.2} bash $T/teamcap.sh $1 > $S/team/$1.log 2>&1
python3 $T/teamread.py $S/cont/$1 > $S/team/$1.txt
