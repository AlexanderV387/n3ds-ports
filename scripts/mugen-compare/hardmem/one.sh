#!/bin/bash
# one.sh NAME P1 P2 STAGE FRAMES (env FAILONE/FAILFROM/FAILMIN)
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S/run
N3DS_SIM_SUMMARY=1 DOLMEXICA_TEAM_TRACE=1 N3DS_SIM_CACHE_DIR=$S/hdcache N3DS_SIM_HEAP=50331648 N3DS_SIM_LINEAR=73400320 DOLMEXICA_ALLOW_MINUS=1 DOLMEXICA_SEED=4 DOLMEXICA_CHAR1="$2" DOLMEXICA_CHAR="$3" DOLMEXICA_WATCH=8 DOLMEXICA_BEHIND_AT=-1 DOLMEXICA_FRAMES=$5 DOLMEXICA_EVERY=100 DOLMEXICA_STAGE="stages/$4.def" DOLMEXICA_EVAL="0|stateno|enemy,stateno|life|enemy,life" setarch -R timeout 200 ${BIN:-$S/sim_camp} --gtest_filter=ContinueHelperTest.JumpedOver > $S/fail/$1.txt 2>&1
echo "$1 exit $? frames $(grep -a -c '^frame' $S/fail/$1.txt)" >> $S/fail/done.txt
