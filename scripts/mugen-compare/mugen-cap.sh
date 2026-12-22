#!/bin/bash
# mugen-cap.sh <mugen dir> <outdir> <p1> <p2> <steps>
# MUGEN 1.1 under wine on Xvfb :99, stage $STAGE (default black): shows P1's
# debug/clipboard (cycles Ctrl+D until the first number read is teamside 1),
# P1 presses x (key l), the game is paused and stepped one tick at a time;
# each tick's clipboard rows are read into <outdir>/mugen.txt.
T=$(dirname "$(readlink -f "$0")")
M="$1"; OUT="$(readlink -f "$2")"; P1="$3"; P2="$4"; N="${5:-60}"
mkdir -p "$OUT"; rm -f "$OUT"/f*.png "$OUT"/s1*.png
export DISPLAY=:99
pgrep -x Xvfb >/dev/null || { (Xvfb :99 -screen 0 1024x768x24 >/dev/null 2>&1 &); sleep 2; }
env -i HOME=/root PATH=/usr/bin:/bin wineserver -k 2>/dev/null
(cd "$M" && env -i HOME=/root PATH=/usr/bin:/bin DISPLAY=:99 WINEDEBUG=-all wine mugen.exe "$P1" "$P2" -s ${STAGE:-black} -rounds 1 > /dev/null 2>&1 &)
sleep ${WAIT:-45}
WIN=$(xdotool search --name "M.U.G.E.N" 2>/dev/null | head -1)
[ -z "$WIN" ] && { echo "no MUGEN window"; exit 1; }
xdotool windowmove "$WIN" 0 0 2>/dev/null; sleep 0.3; xdotool windowfocus "$WIN" 2>/dev/null
CROP=1024x71+0+697
ok=0
for i in 1 2 3 4 5 6 7 8; do
  xdotool keydown --window "$WIN" ctrl; xdotool key --window "$WIN" d; xdotool keyup --window "$WIN" ctrl; sleep 0.5
  import -window root -crop $CROP +repage "$OUT/dbg.png" 2>/dev/null
  ts=$(python3 "$T/mugen_ocr.py" read "$OUT/dbg.png" | awk '{print $2}')
  if [ "$ts" = "1" ]; then ok=1; break; fi
done
[ $ok = 1 ] || { echo "P1's clipboard not shown"; env -i HOME=/root PATH=/usr/bin:/bin wineserver -k; exit 1; }
# P2's keys held all along (HOLD2KEYS, xdotool key names)
for k in $HOLD2KEYS; do xdotool keydown --window "$WIN" $k; done
# paused first; x held over the first steps, so the move starts inside
# the capture
xdotool key --window "$WIN" Pause; sleep 0.5
for k in $(seq 1000 $((1000+N))); do
  import -window root -crop $CROP +repage "$OUT/f$k.png" 2>/dev/null
  # FULLSHOT=1: the whole screen too, small (texts, fades)
  [ -n "$FULLSHOT" ] && import -window root -resize 320x240 "$OUT/s$k.png" 2>/dev/null
  [ $k = 1003 ] && for key in ${P1KEYS:-l}; do xdotool keydown --window "$WIN" $key; done
  [ $k = 1007 ] && for key in ${P1KEYS:-l}; do xdotool keyup --window "$WIN" $key; done
  xdotool key --window "$WIN" Scroll_Lock; sleep 0.12
done
for k in $HOLD2KEYS; do xdotool keyup --window "$WIN" $k; done
env -i HOME=/root PATH=/usr/bin:/bin wineserver -k 2>/dev/null
python3 "$T/mugen_ocr.py" read "$OUT"/f*.png > "$OUT/mugen.txt"
echo "$(wc -l < "$OUT/mugen.txt") ticks read"
