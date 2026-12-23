cd /tmp/claude-0/s/542574617194/scratchpad
tr '\n' '\0' < ${1:-camp/list.txt} | xargs -0 -P4 -I{} bash -c 'IFS="|" read o a b s n f <<< "$1"; bash camp/one.sh "$o" "$a" "$b" "$s" "$n" "$f"' _ {}
touch camp/${2:-alldone}
