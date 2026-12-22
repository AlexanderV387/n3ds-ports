#!/bin/bash
# camsim.sh: camcmp.sh's states again in the simulator, against MUGEN's saved
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S/tools
export EXPRS="time;floor(pos x*100);floor(pos y*100);floor(camerapos x*100);floor(camerapos y*100);floor(vel x*100)"
one() { d=$S/cmp/zcam_$1$2; [ -s $d/mugen.txt ] || exit; [ -n "$2" ] && export SIMSTAGE=stages/black2.def; TAG=$2 SKIPM=1 bash cmp.sh zcam $1 "" 78 > /dev/null 2>&1; echo "== $1$2"; grep -v " ok$" $d/report.txt | cut -c1-190 | head -${LINES_:-12}; }
export -f one; export S
printf '%s\n' "5601" "5602" "5604" "5605" "5604 _b2" "5601 _b2" | xargs -P4 -I{} bash -c 'one {}' 
