#!/bin/bash
# stagecmp.sh [STAGE...]: every stage with the binary OLD and the current one, P1 walking and jumping: $S/stg/STAGE_{old,new}
export S=/tmp/claude-0/s/542574617194/scratchpad; mkdir -p $S/stg
one() { st="$1"; k=$2; b=$3; d="$S/stg/$st"_$k; rm -rf "$d"; mkdir -p "$d"
 RUN=$(mktemp -d "$S/cmprun.XXXXXX"); mkdir -p "$RUN/assets/chars"; for f in $S/run/assets/*; do [ "${f##*/}" = chars ] || ln -s "$f" "$RUN/assets/"; done; python3 -I $S/tools/xpchar.py $S/xp/zw.cns "$RUN/assets/chars"
 (cd "$RUN" && ASAN_OPTIONS=verify_asan_link_order=0 N3DS_SIM_HEAP=100331648 PRISM_LINUX_SCRIPT="450:x;454:none" N3DS_SIM_SHOT=440,470,489 N3DS_SIM_SHOT_DIR="$d" DOLMEXICA_VERSUS=1 DOLMEXICA_STAGE="stages/$st.def" DOLMEXICA_ALLOW_MINUS=1 DOLMEXICA_CHAR1=t_xp DOLMEXICA_CHAR=t_xp DOLMEXICA_BEHIND_AT=-1 DOLMEXICA_FRAMES=495 DOLMEXICA_EVERY=100000 timeout 100 $b --gtest_filter=ContinueHelperTest.JumpedOver > "$d.log" 2>&1); rm -rf "$RUN"; echo "$st $k $(ls "$d" | wc -l) $(grep -c 'ERROR: Add\|SUMMARY' "$d.log")"; }
export -f one
for s in "$@"; do printf '%s\0%s\0%s\0' "$s" old $S/sim_g19 "$s" new ${BIN:-/home/user/imbabura/DolmexicaInfiniteSim}; done | xargs -0 -n3 -P4 bash -c 'one "$0" "$1" "$2"'
