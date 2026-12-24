#!/bin/bash
# eve.sh OUT "p1/p2,p1/p2" [FRAMES]: select screen and fights in turn, the heap laid out as the console's
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S/run
N3DS_SIM_HEAP_PIECES=1 DOLMEXICA_MENUS=1 DOLMEXICA_STAGE="stages/${STAGE:-[MVC2]Circus_Carnival}.def" N3DS_SIM_CACHE_DIR=$S/hdcache N3DS_SIM_HEAP=${HEAP:-49800000} N3DS_SIM_LINEAR=73400320 DOLMEXICA_ALLOW_MINUS=1 DOLMEXICA_FRAMES=${3:-900} DOLMEXICA_FIGHTS="$2" setarch -R timeout ${LIMIT:-280} ${BIN:-$S/sim_pc} --gtest_filter=ContinueHelperTest.SeveralFights > $S/camp/m/$1.txt 2>&1
echo "$1 exit $?"
