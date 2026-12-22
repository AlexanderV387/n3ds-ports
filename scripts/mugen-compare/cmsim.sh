#!/bin/bash
# cmsim.sh NAME...: cm/NAME.keys in the simulator, against MUGEN's capture
# cm/NAME.m: started at the same gametime. cm/NAME.extra: the controllers
# added to -2, cm/NAME.cmds: the commands' file.
S=/tmp/claude-0/s/542574617194/scratchpad; T=$S/tools
one() {
  n=$1; export CMDS=$(cat $S/cm/$n.cmds 2>/dev/null || echo commands.txt) EXTRA="$(cat $S/cm/$n.extra 2>/dev/null)
"
  RUN=$(mktemp -d "$S/cmprun.XXXXXX"); mkdir -p "$RUN/assets/chars"; for f in $S/run/assets/*; do [ "${f##*/}" = chars ] || ln -s "$f" "$RUN/assets/"; done
  python3 -I $T/cmgen.py "$RUN/assets/chars"
  read -r _ _ g _ < $S/cm/$n.m; N=$(wc -l < $S/cm/$n.m); O=$((g + ${OFF:-1}))
  SC=$(awk -F: -v o=$O 'BEGIN{m["U"]="up";m["D"]="down";m["L"]="left";m["R"]="right";m["c"]="r";m["z"]="l"} {k=split($2,a,",");s="";for(i=1;i<=k;i++)if(a[i]!=""){v=(a[i] in m)?m[a[i]]:a[i];s=s (s?",":"") v} printf "%d:%s;",$1+o,s?s:"none"}' $S/cm/$n.keys)
  (cd "$RUN" && ASAN_OPTIONS=verify_asan_link_order=0 N3DS_SIM_HEAP=50331648 DOLMEXICA_CLIPDUMP=1 PRISM_LINUX_SCRIPT="$SC" DOLMEXICA_VERSUS=1 DOLMEXICA_STAGE=stages/black.def DOLMEXICA_ALLOW_MINUS=1 \
   DOLMEXICA_CHAR1=t_cm DOLMEXICA_CHAR=t_cm DOLMEXICA_BEHIND_AT=-1 DOLMEXICA_FRAMES=$((O+N+4)) DOLMEXICA_EVERY=100000 timeout 100 ${BIN:-/home/user/imbabura/DolmexicaInfiniteSim} --gtest_filter=ContinueHelperTest.JumpedOver > $S/cm/$n.log 2>&1)
  rm -rf "$RUN"; grep "ERROR: Add\|SUMMARY\|ssertion" $S/cm/$n.log | head -3
  python3 -I $T/cmcmp.py $n
}
export -f one; export S T
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'one {} > $S/cm/{}.rep 2>&1'
for n in "$@"; do cat $S/cm/$n.rep; done
