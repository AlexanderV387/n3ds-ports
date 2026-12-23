#!/bin/bash
# one.sh OUT P1 P2 STAGE SEED FRAMES: a fight between two CPUs with the console's heap
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S/run; T0=$(date +%s)
N3DS_SIM_SUMMARY=1 N3DS_SIM_CACHE_DIR=$S/hdcache N3DS_SIM_HEAP=50331648 N3DS_SIM_LINEAR=73400320 DOLMEXICA_ALLOW_MINUS=1 DOLMEXICA_SEED=$5 DOLMEXICA_CHAR1="$2" DOLMEXICA_CHAR="$3" \
DOLMEXICA_WATCH=8 DOLMEXICA_BEHIND_AT=-1 DOLMEXICA_FRAMES=$6 DOLMEXICA_EVERY=100000 DOLMEXICA_STAGE="stages/$4.def" DOLMEXICA_TEAM_TRACE=1 \
DOLMEXICA_EVAL="0|stateno|time|anim|ctrl|movetype = H|life|pos x|pos y|enemy,stateno|enemy,time|enemy,anim|enemy,ctrl|enemy,movetype = H|enemy,life|enemy,pos x|enemy,pos y|roundstate|roundno|numhelper|numexplod|numproj|power" \
LD_PRELOAD=$PRE timeout ${LIMIT:-400} ${BIN:-$S/sim_camp} --gtest_filter=ContinueHelperTest.JumpedOver > $S/camp/$1.txt 2>&1
echo "$1|$2|$3|$4|$5|exit $?|$(( $(date +%s)-T0 ))s" >> $S/camp/done.txt
