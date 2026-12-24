#!/bin/bash
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S/run
N3DS_SIM_SUMMARY=1 N3DS_SIM_CACHE_DIR=$S/hdcache N3DS_SIM_HEAP=50331648 N3DS_SIM_LINEAR=73400320 DOLMEXICA_ALLOW_MINUS=1 DOLMEXICA_FRAMES=900 DOLMEXICA_FIGHTS="$2" timeout 300 ${BIN:-$S/sim_camp} --gtest_filter=ContinueHelperTest.SeveralFights > $S/camp/m/$1.txt 2>&1
echo "$1|chain|exit $?|fights $(grep -a -c "^== " $S/camp/m/$1.txt)" >> $S/camp/m/done.txt
