S=/tmp/claude-0/s/542574617194/scratchpad; cd $S; export S
P=("M|New_Kyouki|orochi|tvc-aenslandcastle" "N|wonder_woman|TTA'Android 21|[MVC2]Circus_Carnival" "O|Chun Li xi|Kitana|KOF XIV KYUKUGEN STAGE" "P|Art The Clown|CRFreddy Krueger|Alpine Train" "Q|chucky2|Baiken|thanos_stage" "R|SatanZ2_PATCHED_V5_UPDATED_by_DANZEY|New_Kyouki|GalactusOutpost" "S|Catwoman CVS|Cand|aquarium")
for n in M N O P Q R S; do mkdir -p fail/s$n; done
printf '%s\0' "${P[@]}" | xargs -0 -P4 -I{} bash -c 'IFS="|" read n a b s <<< "$1"; N3DS_SIM_SHOT=700,1500 N3DS_SIM_SHOT_DIR=$S/fail/s$n N3DS_SIM_NOROOM_MIN=131072 N3DS_SIM_NOROOM_FROM=3 bash $S/fail/one.sh $n-long "$a" "$b" "$s" 3000' _ {} 2>/dev/null
sort fail/done.txt; python3 -I fail/fatal.py
