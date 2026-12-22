#!/bin/bash
# camcmp.sh STATE...: camerapos with P1 moved as zcam's states say
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S/tools
export EXPRS="time;floor(pos x*100);floor(pos y*100);floor(camerapos x*100);floor(camerapos y*100);floor(vel x*100)"
for s in "$@"; do bash cmp.sh zcam $s "" ${N:-78} | tail -3; done
