S=/tmp/claude-0/s/542574617194/scratchpad; cd $S/tools
export S; one() { D=$S/cmp/zshake_$1_np; TAG=_np SKIPM=1 EXPRS="$(cat $D/exprs.txt)" bash cmp.sh zshake $1 30 $2 >/dev/null 2>&1; echo "== $1"; grep -v " ok$" $D/report.txt | cut -c1-260 | head -${3:-14}; }
export -f one; for a in "1997 35" "1999 35" "1989 55"; do one $a > $S/cmp/np_${a% *}.o & done; wait; cat $S/cmp/np_*.o
