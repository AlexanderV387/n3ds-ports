#!/bin/bash
# sndsim.sh NAME: battery NAME in the simulator, its sound into sound/NAME.s
S=/tmp/claude-0/s/542574617194/scratchpad; RUN=$(mktemp -d "$S/cmprun.XXXXXX"); trap 'rm -rf "$RUN"' EXIT
mkdir -p "$RUN/assets/chars"; for f in $S/run/assets/*; do [ "${f##*/}" = chars ] || ln -s "$f" "$RUN/assets/"; done
[ -d "$RUN/assets/data" ] && [ -n "$DATA" ] && { rm "$RUN/assets/data"; ln -s "$DATA" "$RUN/assets/data"; }
python3 -I $S/sound/sndgen.py $1 "$RUN/assets/chars"
T=$(python3 -c "import sys; sys.path.insert(0,'$S/sound'); import batteries; print(batteries.B['$1']['ticks'])")
(cd "$RUN" && ASAN_OPTIONS=verify_asan_link_order=0 N3DS_SIM_SOUND=$S/sound/${OUT:-$1}.s \
  DOLMEXICA_VERSUS=1 DOLMEXICA_STAGE=stages/${STAGE:-sndst}.def DOLMEXICA_ALLOW_MINUS=1 DOLMEXICA_CHAR1=t_snd DOLMEXICA_CHAR=${P2:-t_snd} DOLMEXICA_BEHIND_AT=-1 \
  DOLMEXICA_FRAMES=$((T+${MORE:-600})) DOLMEXICA_EVERY=100000 timeout 110 ${BIN:-/home/user/imbabura/DolmexicaInfiniteSim} --gtest_filter=ContinueHelperTest.JumpedOver > "$S/sound/$1.log" 2>&1)
grep "ERROR: Add\|SUMMARY" "$S/sound/$1.log"; ls -la $S/sound/${OUT:-$1}.s
