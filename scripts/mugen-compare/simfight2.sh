#!/bin/bash
# simfight2.sh char1 char2 level frames out   (EVALX overrides the evaluated triggers)
S=/tmp/claude-0/s/542574617194/scratchpad
OUT="$(readlink -f "$5")"
cd $S/run
EV="${EVALX:-0|stateno|movetype = A|statetype = A|ctrl|roundstate|life|enemy,life|p2bodydist x|roundno}"
N3DS_SIM_CACHE_DIR=$S/hdcache N3DS_SIM_HEAP=50331648 N3DS_SIM_LINEAR=76177408 DOLMEXICA_ALLOW_MINUS=1 \
DOLMEXICA_SEED=${SEED:-0} DOLMEXICA_CHAR1="$1" DOLMEXICA_CHAR="$2" DOLMEXICA_WATCH=$3 DOLMEXICA_BEHIND_AT=-1 DOLMEXICA_FRAMES=$4 DOLMEXICA_EVERY=100000 \
DOLMEXICA_EVAL="$EV" \
timeout 900 ${BIN:-/home/user/dolmexicainfinite/DolmexicaInfiniteSim} --gtest_filter=ContinueHelperTest.JumpedOver > "$OUT" 2>&1
