#!/bin/bash
# regress.sh: the simulator again on every comparison already captured from
# MUGEN (SKIPM=1), one summary line each.
S=/tmp/claude-0/s/542574617194/scratchpad
cd $S
# Each line: character state [dist] [anchor state|-] [tag]; a capture made
# with its own EXPRS kept them in exprs.txt.
while read -r CH ST D A TG; do
  [ -z "$CH" ] && continue
  [ "$A" = "-" ] && A=""
  [ "${CH%_KEEP}" != "$CH" ] && CH="${CH%_KEEP}" || CH="${CH//_/ }"
  O=$S/cmp/$(echo "$CH" | tr ' /' '__')_$ST$TG
  N=$(( $(wc -l < "$O/mugen.txt") - 15 ))
  E=""; [ -f "$O/exprs.txt" ] && E=$(cat "$O/exprs.txt")
  r=$(EXPRS="$E" TAG="$TG" SKIPM=1 ANCHOR=${A:-$ST} bash tools/cmp.sh "$CH" "$ST" "$D" "$N" 2>&1 | tail -1)
  printf '%-22s %s | %s\n' "$CH $ST" "$(head -1 $O/report.txt | sed 's/ticks from P1 entering/t from/')" "$r" | cut -c1-260
done < ${LIST:-$S/tools/regress.list}
