#!/bin/bash
# xpsim.sh NAME [ticks]: the same in the simulator, into $S/xp/NAME/s, then compared
S=/tmp/claude-0/s/542574617194/scratchpad; T=$S/tools; N=${2:-60}; OUT=$S/xp/$1/s
mkdir -p "$OUT"; rm -f "$OUT"/*.ppm
RUN=$(mktemp -d "$S/cmprun.XXXXXX"); trap 'rm -rf "$RUN"' EXIT
mkdir -p "$RUN/assets/chars"; for f in $S/run/assets/*; do [ "${f##*/}" = chars ] || ln -s "$f" "$RUN/assets/"; done
python3 -I $T/xpchar.py $S/xp/$1.cns "$RUN/assets/chars" || exit 1
SHOTS=$(seq -s, 698 $((702+N)))
(cd "$RUN" && ASAN_OPTIONS=verify_asan_link_order=0 N3DS_SIM_HEAP=50331648 PRISM_LINUX_SCRIPT="700:x;704:none" N3DS_SIM_SHOT="$SHOTS" N3DS_SIM_SHOT_DIR="$OUT" \
  DOLMEXICA_VERSUS=1 DOLMEXICA_STAGE=stages/${STAGE:-black}.def DOLMEXICA_ALLOW_MINUS=1 DOLMEXICA_CHAR1=t_xp DOLMEXICA_CHAR=t_xp DOLMEXICA_BEHIND_AT=-1 \
  DOLMEXICA_FRAMES=$((706+N)) DOLMEXICA_EVERY=100000 timeout 110 ${BIN:-/home/user/imbabura/DolmexicaInfiniteSim} --gtest_filter=ContinueHelperTest.JumpedOver > "$S/xp/$1/sim.log" 2>&1)
grep "ERROR: Add\|SUMMARY" "$S/xp/$1/sim.log"
python3 -I $T/${CMP:-xpcmp.py} $1
