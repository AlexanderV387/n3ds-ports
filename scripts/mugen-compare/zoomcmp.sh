#!/bin/bash
# zoomcmp.sh STATE STAGE [ticks]: the camera with a zooming stage (SKIPM=1: the simulator alone)
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S/tools
export EXPRS="${EXPRS:-time;floor(pos x*100);floor(pos y*100);floor(camerazoom*10000);floor(camerapos x*100);floor(camerapos y*100);floor(gamewidth*10);floor(gameheight*10);screenwidth;floor(screenpos x*100);floor(screenpos y*100);floor(leftedge*10);floor(topedge*10);floor(backedgedist*10);floor(enemy,screenpos x*100)}"
export WAIT=${WAIT:-20} STAGE=$2 SIMSTAGE=stages/$2.def TAG=_$2
bash cmp.sh zcam $1 "" ${3:-100} | tail -3
