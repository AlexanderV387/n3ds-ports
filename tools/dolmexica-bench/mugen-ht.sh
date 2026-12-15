#!/bin/bash
# usage: mugen-ht.sh <mugen dir> <outdir> <p1> <p2> <steps>
# P1 attacks on "x" (key l); the game is paused and stepped one frame at a time; full screens saved (or CROP).
M="$1"; OUT="$2"; P1="$3"; P2="$4"; N="${5:-60}"
mkdir -p "$OUT"
cd "$M" && env -i HOME=/root PATH=/usr/bin:/bin DISPLAY=:99 WINEDEBUG=-all wine mugen.exe "$P1" "$P2" -s kfm -rounds 1 > /dev/null 2>&1 &
sleep ${WAIT:-45}
WIN=$(DISPLAY=:99 xdotool search --name "M.U.G.E.N" 2>/dev/null | head -1)
export DISPLAY=:99
xdotool windowmove "$WIN" 0 0 2>/dev/null; sleep 0.3; xdotool windowfocus "$WIN" 2>/dev/null
for i in $(seq 1 ${DBG:-1}); do xdotool keydown --window "$WIN" ctrl; xdotool key --window "$WIN" d; xdotool keyup --window "$WIN" ctrl; sleep 0.4; done
import -window root -display :99 "$OUT/full0.png"
xdotool keydown --window "$WIN" l; sleep 0.05; xdotool key --window "$WIN" Pause; xdotool keyup --window "$WIN" l
sleep 0.5
import -window root -display :99 "$OUT/full1.png"
for k in $(seq 100 $((100+N))); do if [ -n "$CROP" ]; then import -window root -display :99 -crop $CROP +repage "$OUT/f$k.png"; else import -window root -display :99 "$OUT/f$k.png"; fi 2>/dev/null; xdotool key --window "$WIN" Scroll_Lock; sleep 0.12; done
env -i HOME=/root PATH=/usr/bin:/bin wineserver -k 2>/dev/null
