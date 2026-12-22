#!/bin/bash
# xpcap.sh NAME [ticks]: $S/xp/NAME.cns's state 5555 in MUGEN 1.1 (640x480),
# one picture a tick, into $S/xp/NAME/m. Then xpsim.sh NAME and xpcmp.py NAME.
S=/tmp/claude-0/s/542574617194/scratchpad; T=$S/tools; M=$S/mugenrun/mugen-1.1b1; N=${2:-40}; OUT=$S/xp/$1/m
mkdir -p "$OUT"; rm -f "$OUT"/*.png
python3 -I $T/xpchar.py $S/xp/$1.cns "$M/chars" || exit 1
sed -E 's/^( *GameWidth *=).*/\1 640/; s/^( *GameHeight *=).*/\1 480/' $S/mugen.cfg.orig > $M/data/mugen.cfg
export DISPLAY=:99
pgrep -x Xvfb >/dev/null || { (Xvfb :99 -screen 0 1024x768x24 >/dev/null 2>&1 &); sleep 2; }
W() { env -i HOME=/root PATH=/usr/bin:/bin "$@"; }
W wineserver -k 2>/dev/null; sleep 2
(cd "$M" && W DISPLAY=:99 WINEDEBUG=-all wine mugen.exe t_xp t_xp -s ${STAGE:-black} -rounds 1 > /dev/null 2>&1 &)
sleep ${WAIT:-20}
WIN=$(xdotool search --name "M.U.G.E.N" 2>/dev/null | head -1)
if [ -n "$WIN" ]; then
  xdotool windowmove "$WIN" 0 0 2>/dev/null; sleep 0.3; xdotool windowfocus "$WIN" 2>/dev/null; sleep 0.3
  eval $(xdotool getwindowgeometry --shell "$WIN" | grep "WIDTH\|HEIGHT\|^X\|^Y"); echo "window $X,$Y ${WIDTH}x$HEIGHT"
  # the debug text away: P1's, P2's, none
  for i in $(seq ${DBG:-2}); do xdotool keydown --window "$WIN" ctrl; xdotool key --window "$WIN" d; xdotool keyup --window "$WIN" ctrl; sleep 0.3; done
  xdotool key --window "$WIN" Pause; sleep 0.5
  for k in $(seq 1000 $((1000+N+9))); do
    import -window root -crop ${WIDTH}x${HEIGHT}+$X+$Y +repage "$OUT/f$k.png" 2>/dev/null
    [ $k = 1003 ] && xdotool keydown --window "$WIN" l
    [ $k = 1007 ] && xdotool keyup --window "$WIN" l
    xdotool key --window "$WIN" Scroll_Lock; sleep 0.1
  done
else echo "no MUGEN window"; fi
W wineserver -k 2>/dev/null; cp $S/mugen.cfg.orig $M/data/mugen.cfg
ls "$OUT" | wc -l
