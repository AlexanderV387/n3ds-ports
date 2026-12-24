# cap.sh LANE P2 SECONDS: t_ky against P2 in MUGEN 1.1, the screen's bottom twice a second in ky/P2_*.png
O=$4; S=/tmp/claude-0/s/542574617194/scratchpad; L=$1; P=$2; T=$3; M=$S/lane$L/mugen; D=:10$L; H=$S/lane$L/home
pgrep -f "Xvfb $D" >/dev/null || { (Xvfb $D -screen 0 1024x768x24 >/dev/null 2>&1 &); sleep 2; }
W() { env -i HOME=$H PATH=/usr/bin:/bin DISPLAY=$D WINEDEBUG=-all "$@"; }
W wineserver -k 2>/dev/null; sleep 1
sed -E 's/^( *GameWidth *=).*/\1 640/; s/^( *GameHeight *=).*/\1 480/' $S/mugen.cfg.orig > $M/data/mugen.cfg
(cd $M && W timeout $((T+30)) wine mugen.exe t_ky $P -s black -rounds ${R:-1} > /dev/null 2>&1 &)
sleep 12; A=$(date +%s%N)
for i in $(seq 1 $((T*2))); do import -display $D -window root $S/ky/${O}_$(printf %04d $i).png; echo "$i $(( ($(date +%s%N)-A)/1000000 ))"; sleep 0.3; done > $S/ky/$O.times
W wineserver -k; cp $S/mugen.cfg.orig $M/data/mugen.cfg
