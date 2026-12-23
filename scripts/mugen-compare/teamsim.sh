#!/bin/bash
# teamsim.sh OUT "TA,TB.." "TD,TE.." RULES FRAMES: teamrun.sh's fight in the simulator ("ta,tb" Turns, "ta+tb" Simul, "ta/tb" Tag, one name: Single);
# RULES as written there; SECONDS_LIMIT: the round's; the trace in $S/team/OUT.sim, pictures at SHOTS in $S/team/OUT_s
S=/tmp/claude-0/s/542574617194/scratchpad; T=$S/tools; OUT=$S/team/$1_s; mkdir -p "$OUT"; rm -f "$OUT"/*.ppm
RUN=$(mktemp -d "$S/cmprun.XXXXXX"); trap 'rm -rf "$RUN"' EXIT
mkdir -p "$RUN/assets/chars"; for f in $S/run/assets/*; do [ "${f##*/}" = chars ] || ln -s "$f" "$RUN/assets/"; done
for f in $S/run/assets/chars/*; do case ${f##*/} in t[a-f]) ;; *) ln -s "$f" "$RUN/assets/chars/";; esac; done
[ -z "$SECONDS_LIMIT" ] || { rm "$RUN/assets/data"; mkdir "$RUN/assets/data"; ln -s $S/run/assets/data/* "$RUN/assets/data/"; rm "$RUN/assets/data/mugen.cfg"; sed "s/^Time = .*/Time = $SECONDS_LIMIT/" $S/run/assets/data/mugen.cfg > "$RUN/assets/data/mugen.cfg"; }
[ -n "$KFM" ] && { rm "$RUN/assets/chars/kfm"; ln -s "$KFM" "$RUN/assets/chars/kfm"; }   # KFM: another kfm to copy (MUGEN 1.1's own: the times depend on its mugenversion)
RULES=$4 python3 -I $T/teamgen.py "$RUN/assets/chars" || exit 1
one() { case $1 in *,*|*+*|*/*) ;; *) echo $1;; esac; }; two() { case $1 in *,*|*+*|*/*) echo $1;; esac; }
(cd "$RUN" && ASAN_OPTIONS=verify_asan_link_order=0 N3DS_SIM_HEAP=${HEAP:-50331648} N3DS_SIM_SHOT="${SHOTS:-1}" N3DS_SIM_SHOT_DIR="$OUT" \
  DOLMEXICA_VERSUS=1 DOLMEXICA_STAGE=stages/${STAGE:-black}.def DOLMEXICA_CHAR1=$(one $2) DOLMEXICA_CHAR=$(one $3) DOLMEXICA_TEAM1=$(two $2) DOLMEXICA_TEAM2=$(two $3) DOLMEXICA_BEHIND_AT=-1 \
  DOLMEXICA_TEAM_TRACE=1 DOLMEXICA_FRAMES=$5 DOLMEXICA_EVERY=100000 timeout ${LIMIT:-100} ${BIN:-/home/user/imbabura/DolmexicaInfiniteSim} --gtest_filter=ContinueHelperTest.JumpedOver > "$S/team/$1.log2" 2>&1; echo "exit $?")
grep "^team" "$S/team/$1.log2" > $S/team/$1.sim; grep "ERROR: Add\|SUMMARY\|FAILED" "$S/team/$1.log2"
