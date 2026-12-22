#!/bin/bash
# cmcap.sh NAME TICKS: cm/NAME.keys played in MUGEN, a tick at a time, into
# cm/NAME.m ("tick numbers...": the clipboard after that tick's keys)
S=/tmp/claude-0/s/542574617194/scratchpad; T=$S/tools; M=$S/mugenrun/mugen-1.1b1; N=${2:-250}; OUT=$S/cm/$1.png
mkdir -p "$OUT"; rm -f "$OUT"/*.png; python3 -I $T/cmgen.py "$M/chars" || exit 1
export DISPLAY=:99
pgrep -x Xvfb >/dev/null || { (Xvfb :99 -screen 0 1024x768x24 >/dev/null 2>&1 &); sleep 2; }
W() { env -i HOME=/root PATH=/usr/bin:/bin "$@"; }
W wineserver -k 2>/dev/null; sleep 1; (python3 $T/scrollmod.py >/dev/null &); sleep 0.5
(cd "$M" && W DISPLAY=:99 WINEDEBUG=-all wine mugen.exe t_cm ${P2:-t_cm} -s black -rounds 1 > /dev/null 2>&1 &)
sleep ${WAIT:-12}
WIN=$(xdotool search --name "M.U.G.E.N" 2>/dev/null | head -1); [ -z "$WIN" ] && { echo "no window"; W wineserver -k; exit 1; }
xdotool windowmove $WIN 0 0; sleep 0.3; xdotool windowfocus $WIN; CROP=1024x71+0+697; ok=0
for i in $(seq 14); do
  xdotool keydown --window $WIN ctrl; xdotool key --window $WIN d; xdotool keyup --window $WIN ctrl; sleep 0.4
  import -window root -crop $CROP +repage "$S/cm/dbg.png"
  [ "$(python3 $T/mugen_ocr.py read $S/cm/dbg.png | awk '{print $2}')" = 1 ] && { ok=1; break; }
done
[ $ok = 1 ] || { echo "P1's clipboard not shown"; W wineserver -k; exit 1; }
xdotool key --window $WIN Pause; sleep 0.4
python3 $T/cmplay.py $WIN $1 $N "$OUT"
W wineserver -k 2>/dev/null
python3 $T/mugen_ocr.py read "$OUT"/f*.png > $S/cm/$1.m; wc -l < $S/cm/$1.m; awk '{if(NR>1&&$3!=g+1)print "step of",$3-g,"at",$1; g=$3}' $S/cm/$1.m | head
python3 -I $T/cmcheck.py $1
