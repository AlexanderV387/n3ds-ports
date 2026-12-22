#!/bin/bash
# loadcheck.sh NAME: does MUGEN load the battery's character? Its error in loadcheck.png
S=/tmp/claude-0/s/542574617194/scratchpad; M=$S/mugenrun/mugen-1.1b1; export DISPLAY=:99
W() { env -i HOME=/root PATH=/usr/bin:/bin "$@"; }
python3 -I $S/tools/xpchar.py $S/xp/$1.cns "$M/chars"
(cd "$M" && W DISPLAY=:99 WINEDEBUG=-all timeout 25 wine mugen.exe t_xp t_xp -s black -rounds 1 > /dev/null 2>&1 &)
sleep 9; [ -n "$KEY" ] && { xdotool mousemove 400 350 click 1; for i in 1 2 3 4 5 6 7 8; do xdotool click ${KEY}; done; sleep .5; }; import -window root $S/loadcheck.png; W wineserver -k; tail -3 $M/mugen.log
