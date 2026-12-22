#!/bin/bash
# teamtour.sh OUT "FRAME:KEYS..." FRAMES SHOTS: from the title in the simulator, with ta to tf (runteam); "60 down" presses 4 frames
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S/runteam || exit 1; O=$S/team/$1; mkdir -p $O; rm -f $O/*.ppm
s=""; set -- "$1" "$2" "$3" "$4"; for k in $2; do f=${k%%:*}; s="$s$f:${k#*:};$((f+4)):none;"; done
N3DS_SIM_ROMFS=/home/user/imbabura/3ds N3DS_SIM_HEAP=${HEAP:-100331648} DOLMEXICA_ALLOW_MINUS=1 ASAN_OPTIONS=verify_asan_link_order=0 PRISM_LINUX_SCRIPT="$s" DOLMEXICA_FRAMES=$3 N3DS_SIM_SHOT=$4 N3DS_SIM_SHOT_DIR=$O \
 timeout 110 ${BIN:-/home/user/imbabura/DolmexicaInfiniteSim} --gtest_filter=ContinueHelperTest.ScreenTour > $O.log 2>&1; echo "$1 $? $(grep -c 'next screen' $O.log) screens, $(grep -c 'ERROR: Add\|SUMMARY' $O.log) faults"
