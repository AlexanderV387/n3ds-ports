#!/bin/bash
# sndcap.sh NAME [LANE]: MUGEN 1.1 playing battery NAME, its sound into sound/NAME.m (44100 stereo s16)
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S; L=${2:-0}
case $L in 0) M=$S/mugenrun/mugen-1.1b1; D=:99; H=/root;; 1) M=$S/lane1/mugen; D=:101; H=$S/lane1/home;; 2) M=$S/lane2/mugen; D=:102; H=$S/lane2/home;; esac
export XDG_RUNTIME_DIR=$S/pulse PULSE_SERVER=unix:/tmp/pulse-mug
SINK=mug$L; pactl list short sinks | grep -q "$SINK\b" || pactl load-module module-null-sink sink_name=$SINK rate=44100 channels=2 > /dev/null
python3 -I sound/sndgen.py $1 $M/chars; T=$(python3 -c "import sys; sys.path.insert(0,'$S/sound'); import batteries; print(batteries.B['$1']['ticks'])")
W() { env -i HOME=$H PATH=/usr/bin:/bin DISPLAY=$D PULSE_SERVER=$PULSE_SERVER PULSE_SINK=$SINK WINEDEBUG=-all "$@"; }
W wineserver -k 2>/dev/null; sleep 1
[ -n "$GW" ] && sed -E "s/^( *GameWidth *=).*/\1 $GW/; s/^( *GameHeight *=).*/\1 $((GW*3/4))/" $S/mugen.cfg.orig > $M/data/mugen.cfg
[ -n "$WC" ] && sed -E "s/^( *WavChannels *=).*/\1 $WC/" $S/mugen.cfg.orig > $M/data/mugen.cfg
[ -n "$PW" ] && sed -E "s/^( *PanningWidth *=).*/\1 $PW/" $S/mugen.cfg.orig > $M/data/mugen.cfg
(cd $M && W timeout $((T/50+40)) wine mugen.exe t_snd ${P2:-t_snd} -s ${STAGE:-sndst} -rounds ${RN:-1} > /dev/null 2>&1 &)
timeout $((T/55+${WAIT:-26})) parec -d $SINK.monitor --format=s16le --rate=44100 --channels=2 > sound/${OUT:-$1}.m
DISPLAY=$D import -window root sound/${OUT:-$1}.png; W wineserver -k; ls -la sound/${OUT:-$1}.m
[ -n "$GW$PW$WC" ] && cp $S/mugen.cfg.orig $M/data/mugen.cfg
