# real.sh "NAME LANE STEPS" ...: MUGEN tick by tick, several at once in their lanes; what came out empty (a key lost while loading) once more
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S
one() { FAST=1 EXTRA="1500 l 1200 step:$3" W=${W:-4500} LANE=$2 timeout 118 bash simul/one.sh $1 0 0 0 99 3 > simul/$1.l 2>&1; [ $(wc -l < simul/$1.txt) -gt 50 ]; }
for a in "$@"; do (one $a || { sleep 1; W=5500 one $a; }; set -- $a; echo "$1 $(wc -l < simul/$1.txt)") & done; wait
