#!/bin/bash
# sim-p1x.sh p1 p2 evals from frames out [press frame]: versus (P2 idle), P1 presses x at frame 700 (as MUGEN's test hook)
S=/tmp/claude-0/s/542574617194/scratchpad
OUT="$(readlink -f "$6")"; cd $S/run
N3DS_SIM_HEAP=50331648 DOLMEXICA_EVAL="$3" DOLMEXICA_EVAL_FROM=$4 PRISM_LINUX_SCRIPT="${PRESS:-700}:x;$(( ${PRESS:-700}+4 )):none" DOLMEXICA_VERSUS=1 DOLMEXICA_ALLOW_MINUS=1 DOLMEXICA_CHAR1="$1" DOLMEXICA_CHAR="$2" DOLMEXICA_BEHIND_AT=-1 DOLMEXICA_FRAMES=$5 DOLMEXICA_EVERY=100000 timeout 900 ${BIN:-/home/user/dolmexicainfinite/DolmexicaInfiniteSim} --gtest_filter='ContinueHelperTest.JumpedOver' 2>&1 | grep "eval" | sed 's/eval //' > "$OUT"
