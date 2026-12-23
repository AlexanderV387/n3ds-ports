S=/tmp/claude-0/s/542574617194/scratchpad; L=$1; N=$2; T=${3:-45}
case $L in 0) M=$S/mugenrun/mugen-1.1b1; D=:99; H=/root;; 1) M=$S/lane1/mugen; D=:101; H=$S/lane1/home;; 2) M=$S/lane2/mugen; D=:102; H=$S/lane2/home;; esac
pgrep -f "Xvfb $D" >/dev/null || { (Xvfb $D -screen 0 1024x768x24 >/dev/null 2>&1 &); sleep 2; }
W() { env -i HOME=$H PATH=/usr/bin:/bin DISPLAY=$D WINEDEBUG=-all "$@"; }
W wineserver -k 2>/dev/null; sleep 1
sed -E 's/^( *GameWidth *=).*/\1 640/; s/^( *GameHeight *=).*/\1 480/' $S/mugen.cfg.orig > $M/data/mugen.cfg
(cd $M && W timeout $((T+15)) wine mugen.exe t_rw$N t_rw$N -s black -rounds 1 > /dev/null 2>&1 &)
for i in $(seq 18 2 $T); do [ $i = 18 ] && sleep 18 || sleep 2; DISPLAY=$D import -window root $S/rw/m${N}_$i.png; done; W wineserver -k; cp $S/mugen.cfg.orig $M/data/mugen.cfg
