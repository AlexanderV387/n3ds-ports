# clip.sh NAME FROM: the simulator's clip lines of simul/NAME (side 1's), like teamread's
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S
(STILL=${STILL-1} EXPRS=$(tr -d '\n' < simul/$1.ex) DOLMEXICA_CLIPDUMP=${WHO:-3} SHOTS=${3:-1} bash tools/teamsim.sh c_$1 ta+tb td+te $S/simul/$1.rules ${2:-480} >/dev/null; grep -a "^clip" team/c_$1.log2 | sed 's/ , / /g;s/n3dssim.*//;s/round 1 frame.*//;s/^clip //' > team/c_$1.txt)
