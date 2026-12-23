# ticks.sh: all the measured scenes again, four at a time, the sim against MUGEN's numbers
cd "$(dirname "$0")/.."; export KFM=$PWD/mugenrun/mugen-1.1b1/chars/kfm
LIST="${*:-w1:200:640 w2:5000:700 w3:5000:640 w4:200:700 v1:8000:560 s1:230:640 s2:810:640 j1:40:600 j2:8000:600 t1:8000:600:c q3:8001:640 u1:200:640:c u2:200:640:c k1:52:640 m1:8000:520:43 m3:8003:520:43 m4:8009:540:42}"
# c: with the CPU; 43, 42: Simul, seen by the third or second player
run() { IFS=: read n st fr c <<< "$1"; if [ "${c:0:1}" = 4 ]; then WHO=${c:1} bash team/clip4.sh $n $fr 1; elif [ "$c" = c ]; then STILL= bash team/clip.sh $n $fr 1; else bash team/clip.sh $n $fr 1; fi; } >/dev/null 2>&1
export -f run; echo $LIST | tr ' ' '\n' | xargs -P4 -I{} bash -c 'run {}'
for e in $LIST; do IFS=: read n st fr c <<< "$e"
  [ $st = X ] && st=$(awk '$7>0&&$7!=5900&&$7!=190&&$7!=191{print $7;exit}' simul/$n.txt)
  echo "== $n $st"; TOL=2 python3 team/tick.py $n $st | cut -c1-170 | grep -v "same$\|^offset" | grep -v "{'Etime': ([0-9]*, [0-9]*)}$" | head -${LINES_MAX:-9}; done
