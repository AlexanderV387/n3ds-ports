#!/bin/bash
# teams.sh OUT TEAM1 TEAM2 STAGE SEED FRAMES ("a,b" Turns, "a+b" Simul, "a/b" Tag)
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S/run; T0=$(date +%s)
N3DS_SIM_SUMMARY=1 N3DS_SIM_CACHE_DIR=$S/hdcache N3DS_SIM_HEAP=50331648 N3DS_SIM_LINEAR=73400320 DOLMEXICA_ALLOW_MINUS=1 DOLMEXICA_SEED=$5 DOLMEXICA_TEAM1="$2" DOLMEXICA_TEAM2="$3" DOLMEXICA_WATCH=8 DOLMEXICA_BEHIND_AT=-1 DOLMEXICA_FRAMES=$6 DOLMEXICA_EVERY=100000 DOLMEXICA_STAGE="stages/$4.def" DOLMEXICA_TEAM_TRACE=1 timeout 300 ${BIN:-$S/sim_camp} --gtest_filter=ContinueHelperTest.JumpedOver > $S/camp/m/$1.txt 2>&1
echo "$1|$2|$3|$4|exit $?|$(( $(date +%s)-T0 ))s|rounds $(grep -a -c "^round " $S/camp/m/$1.txt)|last $(grep -a "^team" $S/camp/m/$1.txt | tail -1 | cut -c1-150)" >> $S/camp/m/done.txt
