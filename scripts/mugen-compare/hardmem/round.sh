# round.sh NAME P1 P2 STAGE: lists the big requests, then refuses one of each kind
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S; M=${MIN:-262144}
N3DS_SIM_NOROOM_MIN=$M bash fail/one.sh $1 "$2" "$3" "$4" 600; python3 -I fail/sites.py $1 > fail/$1.kinds
export S M A="$2" B="$3" C="$4" N=$1; cat fail/$1.sites | xargs -P4 -I{} bash -c 'N3DS_SIM_NOROOM_MIN=$M N3DS_SIM_NOROOM_ONE={} bash $S/fail/one.sh $N-{} "$A" "$B" "$C" 600' 2>/dev/null
echo "== $1: $(wc -l < fail/$1.sites) kinds"; grep "^$1-" fail/done.txt | grep -v "exit 0" | while read n x; do k=${n#$1-}; echo "$n $x: $(grep "#$k " fail/$1.kinds | cut -c1-330)"; done
