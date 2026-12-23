#!/bin/bash
# teamreal.sh OUT "A,B.." "C,D.." KO FRAMES: real characters in teams ("A,B" Turns, "A+B" Simul, "A/B" Tag), one falling 200 ticks into each round as KO says ("1221", 0 both)
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S/run || exit 1; O=$S/team/$1; mkdir -p $O; rm -f $O/*.ppm
one() { case $1 in *,*|*+*|*/*) ;; *) echo "$1";; esac; }; two() { case $1 in *,*|*+*|*/*) echo "$1";; esac; }
ASAN_OPTIONS=verify_asan_link_order=0 N3DS_SIM_SUMMARY=1 N3DS_SIM_HEAP=${HEAP:-100331648} N3DS_SIM_SHOT="${SHOTS:-1}" N3DS_SIM_SHOT_DIR=$O DOLMEXICA_ALLOW_MINUS=1 \
  DOLMEXICA_STAGE=stages/${STAGE:-kfm}.def DOLMEXICA_CHAR1=$(one "$2") DOLMEXICA_CHAR=$(one "$3") DOLMEXICA_TEAM1=$(two "$2") DOLMEXICA_TEAM2=$(two "$3") DOLMEXICA_BEHIND_AT=-1 DOLMEXICA_TEAM_KO=${T:-200}:$4 \
  DOLMEXICA_TEAM_TRACE=1 DOLMEXICA_FRAMES=$5 DOLMEXICA_EVERY=100000 timeout ${LIMIT:-110} ${BIN:-/home/user/imbabura/DolmexicaInfiniteSim} --gtest_filter=ContinueHelperTest.JumpedOver > $O.log 2>&1
echo "$1 exit $? faults $(grep -c "ERROR: Add\|SUMMARY" $O.log)"; grep -a "^round" $O.log | cut -c1-110; grep -a "linear" $O.log | cut -c1-200
