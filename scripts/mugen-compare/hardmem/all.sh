# all.sh TAG: three heavy pairs, every request of LIMIT bytes and more refused after the fight screen's own 3 MB
S=/tmp/claude-0/s/542574617194/scratchpad; export S
P=("A|wonder_woman|TTA'Android 21|[MVC2]Circus_Carnival" "B|New_Kyouki|orochi|tvc-aenslandcastle" "C|CRFreddy Krueger|SatanZ2_PATCHED_V5_UPDATED_by_DANZEY|KOF XIV KYUKUGEN STAGE" "D|FINFANGFOOM|MVC2_Rogue|Aensland_Castle" "E|elastigirl|LadyDimitrescuFF|aquarium")
for p in "${P[@]}"; do for m in ${LIMITS:-131072 262144 524288 1048576}; do printf '%s|%s\0' "$p" $m; done; done | xargs -0 -P4 -I{} bash -c 'IFS="|" read n a b s m <<< "$1"; N3DS_SIM_NOROOM_MIN=$m N3DS_SIM_NOROOM_FROM=${FROM:-3} bash $S/fail/one.sh $n-all$m "$a" "$b" "$s" 600' _ {} 2>/dev/null
grep -a "all" $S/fail/done.txt | sort
