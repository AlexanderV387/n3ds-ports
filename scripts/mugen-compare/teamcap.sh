#!/bin/bash
# teamcap.sh OUT: MUGEN 1.1 with ta to tf (teamgen.py); keys: ACT="ms key ms key..."; pictures every STEP s in $S/cont/OUT
S=/tmp/claude-0/s/542574617194/scratchpad; D=$S/mugenrun/mugen-1.1b1; WH=/root; DSP=:98; [ -n "$LANE" ] && { D=$S/lane$LANE/mugen; WH=$S/lane$LANE/home; DSP=:10$LANE; }; O=$S/cont/$1; mkdir -p $O; rm -f $O/*.png
export DISPLAY=$DSP; xdpyinfo >/dev/null 2>&1 || { (Xvfb $DSP -screen 0 1280x800x24 >/dev/null 2>&1 &); sleep 2; }
env -i HOME=$WH PATH=/usr/bin:/bin wineserver -k 2>/dev/null
grep -q "^ta, stages/black.def" $D/data/select.def || cp $D/data/select.def $D/../select.def.keep
printf "[Characters]\nta, stages/black.def\ntb, stages/black.def\ntc, stages/black.def\ntd, stages/black.def\nte, stages/black.def\ntf, stages/black.def\n[ExtraStages]\nstages/black.def\n[Options]\narcade.maxmatches = 6,0,0,0,0,0,0,0,0,0\nteam.maxmatches = 2,0,0,0,0,0,0,0,0,0\n" > $D/data/select.def
trap 'cp $D/../select.def.keep $D/data/select.def; env -i HOME=$WH PATH=/usr/bin:/bin wineserver -k 2>/dev/null' EXIT
(cd $D && env -i HOME=$WH PATH=/usr/bin:/bin DISPLAY=$DSP WINEDEBUG=-all wine mugen.exe > /dev/null 2>&1 &)
for i in $(seq 60); do sleep 1; WIN=$(xdotool search --name "M.U.G.E.N" 2>/dev/null | head -1); [ -n "$WIN" ] && break; done
[ -z "$WIN" ] && { echo "no MUGEN window"; exit 1; }
echo "window after $i s"; sleep ${WAIT:-3}; xdotool windowmove $WIN 0 0; sleep .3; xdotool windowfocus $WIN
key() { case $1 in step:*) xdotool key --window $WIN Pause; sleep .2; for i in $(seq ${1#step:}); do xdotool key --window $WIN Scroll_Lock; sleep ${TICK:-.05}; shot 1; done; stepped=1;; down:*) xdotool keydown --window $WIN ${1#down:};; up:*) xdotool keyup --window $WIN ${1#up:};; ctrl+*) xdotool keydown --window $WIN ctrl; xdotool key --window $WIN ${1#ctrl+}; xdotool keyup --window $WIN ctrl;; *) xdotool keydown --window $WIN $1; sleep ${HOLD:-.12}; xdotool keyup --window $WIN $1;; esac; }
n=1000; shot() { [ -n "$FAST" ] && { [ $# = 0 ] || xwd -silent -root -out $O/$n.xwd; n=$((n+1)); return; }; import -window root $CROP $O/$n.png; n=$((n+1)); }
set -- $ACT; t0=$(date +%s%N)
while [ $# -gt 0 ]; do end=$(( $(date +%s%N) + $(($1*${SCALE:-1}))000000 )); while [ $(date +%s%N) -lt $end ]; do [ -n "$FAST" ] || shot 1; sleep ${STEP:-.25}; done; [ -n "$2" ] && { echo "$2 at $n"; key $2; }; shift 2 2>/dev/null || shift; done
ls $O | wc -l
[ -n "$FAST" ] && { ls $O/*.xwd | xargs -P3 -I{} sh -c 'convert xwd:{} $CROP $(echo {} | sed s/xwd$/png/); rm {}'; }   # FAST=1: pictures only of the steps ("step:N" in ACT: paused, N ticks one by one)
