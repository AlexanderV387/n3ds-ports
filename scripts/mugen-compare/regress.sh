#!/bin/bash
# regress.sh: the simulator again on every comparison already captured from
# MUGEN (SKIPM=1), four at a time, one summary line each.
S=/tmp/claude-0/s/542574617194/scratchpad
cd $S
one() {
  read -r CH ST D A TG <<< "$1"
# Each line: character state [dist] [anchor state|-] [tag]; a capture made
# with its own EXPRS kept them in exprs.txt, DUMMY, HOLD2 and P1KEYS in env.txt.
  [ "$A" = "-" ] && A=""
  [ "${CH%_KEEP}" != "$CH" ] && CH="${CH%_KEEP}" || CH="${CH//_/ }"
  O=$S/cmp/$(echo "$CH" | tr ' /' '__')_$ST$TG
  N=$(( $(wc -l < "$O/mugen.txt") - 15 ))
  E=""; [ -f "$O/exprs.txt" ] && E=$(cat "$O/exprs.txt")
  DUMMY=""; HOLD2=""; P1KEYS=""; DUMMYLIFE=""; [ -f "$O/env.txt" ] && . "$O/env.txt"
  r=$(DUMMYLIFE="$DUMMYLIFE" DUMMY="$DUMMY" HOLD2="$HOLD2" P1KEYS="$P1KEYS" EXPRS="$E" TAG="$TG" SKIPM=1 ANCHOR=${A:-$ST} bash tools/cmp.sh "$CH" "$ST" "$D" "$N" 2>&1 | tail -1)
  printf '%-22s %s | %s\n' "$CH $ST" "$(head -1 $O/report.txt | sed 's/ticks from P1 entering/t from/')" "$r" | cut -c1-260
}
export -f one; export S
grep -v "^ *$" ${LIST:-$S/tools/regress.list} | xargs -d "\n" -P 4 -I{} bash -c 'one "$1"' _ {}
