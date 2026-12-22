# combo.sh A B: pictures of the first combo of a fight, in the 3DS's width
S=/tmp/claude-0/s/542574617194/scratchpad; d="$S/combo/$3"; mkdir -p $d; rm -f $d/*; E="0|life|enemy,life|hitcount|enemy,hitcount|numtarget|enemy,numtarget"
EVALX="$E" BIN=$S/sim_wide bash simfight2.sh "$1" "$2" 8 2400 $d/a.txt
F=$(python3 - $d/a.txt <<'P'
import re,sys
r=[];last=None;n=0
for l in open(sys.argv[1]):
    m=re.search(r'frame (\d+): eval .*\[hitcount\] = (-?\d+) \[enemy,hitcount\] = (-?\d+)',l)
    if m and max(int(m[2]),int(m[3]))>=2: r.append(int(m[1]))
print(','.join(str(r[0]+k) for k in(3,15,40,90,130,170)) if r else '')
P
); echo "$3 frames $F"; grep -m1 "eval" $d/a.txt | cut -c1-200
[ -n "$F" ] && N3DS_SIM_SIDE_MARGIN=40 N3DS_SIM_SHOT_DIR=$d N3DS_SIM_SHOT=$F EVALX="$E" BIN=$S/sim_wide bash simfight2.sh "$1" "$2" 8 2400 $d/b.txt
