#!/bin/bash
# cmp.sh <character folder> <state> [dist] [ticks]
# One move of a character, tick by tick, in MUGEN 1.1 and in the simulator.
# P1 = a test copy of the character (t_p1) that on "x" goes to <state>
# (at <dist> from P2 if given); P2 = Kung Fu Man standing still (t_dummy).
# DUMMY=guard: P2 keeps control and does not walk, HOLD2=right: P2 holds
# back (it guards). Values: $EXPRS (';'-separated MUGEN expressions) or the default set.
# Output in $S/cmp/<character>_<state>/: mugen.txt, sim.txt, report.txt
S=/tmp/claude-0/s/542574617194/scratchpad
T=$S/tools; M=$S/mugenrun/mugen-1.1b1; R=$S/run/assets/chars
CH="$1"; ST="$2"; DIST="$3"; N="${4:-60}"
EXPRS="${EXPRS:-time;anim;animelemno(0);ctrl;floor(p2dist x*100);floor(pos y*100);floor(vel x*100);floor(vel y*100);power;life;enemy,stateno;enemy,life;floor(enemy,vel x*100);floor(enemy,vel y*100);floor(enemy,pos y*100);numhelper;numexplod;numproj;movehit;movecontact;hitcount}"
ALL="teamside;gametime;stateno;$EXPRS"
OUT=$S/cmp/$(echo "$CH" | tr ' /' '__')_$ST$TAG; mkdir -p "$OUT"
D=""; [ -n "$DIST" ] && D="--dist $DIST"
RUN=$S/run; SRC=$R; MROOT="$M/chars"
if [ -n "$SKIPM" ]; then
  # simulator only: a run folder of its own (links to the real one), so
  # several can run at once and MUGEN's test copies are left alone
  RUN=$(mktemp -d "$S/cmprun.XXXXXX"); trap 'rm -rf "$RUN"' EXIT
  ln -s $S/run/* "$RUN/"; rm "$RUN/assets"; mkdir -p "$RUN/assets/chars"
  for f in $S/run/assets/*; do [ "${f##*/}" = chars ] || ln -s "$f" "$RUN/assets/"; done
  for f in $S/run/assets/chars/*; do case "${f##*/}" in t_p1|t_dummy) ;; *) ln -s "$f" "$RUN/assets/chars/";; esac; done
  R="$RUN/assets/chars"; MROOT=""
  # SIMTIME: mugen.cfg's Time (the round's) for the simulator
  if [ -n "$SIMTIME" ]; then
    rm "$RUN/assets/data"; cp -r $S/run/assets/data "$RUN/assets/data"
    sed -i -E "s/^ *Time *= *[0-9-]+/Time = $SIMTIME/I" "$RUN/assets/data/mugen.cfg"
  fi
fi
python3 $T/mktest.py "$SRC/$CH" t_p1 --roots ${MROOT:+"$MROOT"} "$R" --state "$ST" $D --exprs "$ALL" > /dev/null || exit 1
L=""; [ -n "$DUMMYLIFE" ] && L="--life $DUMMYLIFE"
python3 $T/mktest.py "$SRC/kfm" t_dummy --roots ${MROOT:+"$MROOT"} "$R" --dummy ${DUMMY:-stand} $L > /dev/null || exit 1
# HOLD2: what P2 holds all along ("right" = back, "down,right"...); in MUGEN
# its keys (mugen.cfg: Left a, Right d, Crouch s, Jump w)
# P1KEYS: what P1 presses instead of x ("right", "down,b"...), 4 ticks
P1KEYS_ARG="$P1KEYS"; P1KEYS=${P1KEYS:-x}
K1=""; for b in ${P1KEYS//,/ }; do case $b in x) K1="$K1 l";; y) K1="$K1 semicolon";; z) K1="$K1 apostrophe";; a) K1="$K1 comma";; b) K1="$K1 period";; c) K1="$K1 slash";; left) K1="$K1 Left";; right) K1="$K1 Right";; down) K1="$K1 Down";; up) K1="$K1 Up";; esac; done
K2=""; for b in ${HOLD2//,/ }; do case $b in left) K2="$K2 a";; right) K2="$K2 d";; down) K2="$K2 s";; up) K2="$K2 w";; esac; done
# MUGEN
if [ -z "$SKIPM" ]; then
  P1KEYS="$K1" HOLD2KEYS="$K2" bash $T/mugen-cap.sh "$M" "$OUT/m" t_p1 t_dummy $((N + 15)) || exit 1
  cp "$OUT/m/mugen.txt" "$OUT/mugen.txt"
  echo "$EXPRS" > "$OUT/exprs.txt"
  printf 'DUMMY=%s\nHOLD2=%s\nP1KEYS=%s\nDUMMYLIFE=%s\n' "$DUMMY" "$HOLD2" "${P1KEYS_ARG}" "$DUMMYLIFE" > "$OUT/env.txt"
fi
# simulator: x pressed at frame 700 (P2 stands: versus mode, no AI); P1's
# clipboard parameters dumped as it sets them (DOLMEXICA_CLIPDUMP)
(cd "$RUN" && PRISM_LINUX_HOLD2="$HOLD2" N3DS_SIM_HEAP=50331648 DOLMEXICA_CLIPDUMP=1 PRISM_LINUX_SCRIPT="700:$P1KEYS;704:none" \
  DOLMEXICA_VERSUS=1 DOLMEXICA_STAGE=${SIMSTAGE:-stages/black.def} DOLMEXICA_ALLOW_MINUS=1 DOLMEXICA_CHAR1=t_p1 DOLMEXICA_CHAR=t_dummy DOLMEXICA_BEHIND_AT=-1 \
  DOLMEXICA_FRAMES=$((720 + N)) DOLMEXICA_EVERY=100000 timeout 900 ${BIN:-/home/user/dolmexicainfinite/DolmexicaInfiniteSim} \
  --gtest_filter='ContinueHelperTest.JumpedOver' 2>&1 | grep "^clip" | tail -n $((N + 40)) > "$OUT/sim.txt")
python3 $T/compare.py "$OUT/mugen.txt" "$OUT/sim.txt" "${ANCHOR:-$ST}" "$EXPRS" "$OUT/report.txt"
head -3 "$OUT/report.txt"; tail -1 "$OUT/report.txt"
