S=/tmp/claude-0/s/542574617194/scratchpad; cd $S/tools
export EXPRS="time;animelemno(0);hitpausetime;movehit;enemy,stateno;enemy,time;floor(enemy,pos x*100);floor(enemy,pos y*100);floor(enemy,vel x*100);floor(enemy,vel y*100);enemy,anim;enemy,animelemno(0);enemy,hitshakeover;enemy,hitover;enemy,gethitvar(hittime);enemy,gethitvar(slidetime);enemy,ctrl"
TAG=_np bash cmp.sh zshake $1 30 $2 >/dev/null 2>&1; grep -v " ok$" $S/cmp/zshake_$1_np/report.txt | cut -c1-300 | head -${3:-25}
