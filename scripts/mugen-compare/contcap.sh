#!/bin/bash
# contcap.sh OUT: MUGEN 1.1's continue screen: arcade with t_cont (dies at once) against kfm;
# after it, keys: ACT="wait key wait key..."; a picture every 0.25 s.
S=/tmp/claude-0/s/542574617194/scratchpad; D=$S/mugenrun/mugen-1.1b1; O=$S/cont/$1; mkdir -p $O; rm -f $O/*.png
export DISPLAY=:99; pgrep -x Xvfb >/dev/null || { (Xvfb :99 -screen 0 1024x768x24 >/dev/null 2>&1 &); sleep 2; }
env -i HOME=/root PATH=/usr/bin:/bin wineserver -k 2>/dev/null
cp $D/data/select.def $S/select.def.keep
printf "[Characters]\nt_cont, ${STG:-stages/black.def}, order=2\nkfm, ${STG:-stages/black.def}\n[ExtraStages]\n[Options]\narcade.maxmatches = 1,1,0,0,0,0,0,0,0,0\nteam.maxmatches = 1,0,0,0,0,0,0,0,0,0\n" > $D/data/select.def
trap 'cp $S/select.def.keep $D/data/select.def; env -i HOME=/root PATH=/usr/bin:/bin wineserver -k 2>/dev/null' EXIT
(cd $D && env -i HOME=/root PATH=/usr/bin:/bin DISPLAY=:99 $MENV WINEDEBUG=-all wine mugen.exe > /dev/null 2>&1 &)
sleep ${WAIT:-20}
WIN=$(xdotool search --name "M.U.G.E.N" | head -1); xdotool windowmove $WIN 0 0; sleep .3; xdotool windowfocus $WIN
key() { xdotool keydown --window $WIN $1; sleep .12; xdotool keyup --window $WIN $1; }
n=1000; shot() { import -window root $O/$n.png; n=$((n+1)); }
set -- $ACT; t0=$(date +%s%N)
while [ $# -gt 0 ]; do end=$(( $(date +%s%N) + ${1}000000 )); while [ $(date +%s%N) -lt $end ]; do shot; sleep ${STEP:-.25}; done; [ -n "$2" ] && { echo "$2 at $n $(date +%s.%N)"; key $2; }; shift 2 2>/dev/null || shift; done
ls $O | wc -l
