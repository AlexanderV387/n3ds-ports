#!/bin/bash
# one.sh OUT N1 N2 SECS TIME "NCTRLD": rules in simul/OUT.rules, exprs in simul/OUT.ex
S=/tmp/claude-0/s/542574617194/scratchpad; T=$S/tools; D=$S/mugenrun/mugen-1.1b1; [ -n "$LANE" ] && D=$S/lane$LANE/mugen; cd $S
export STILL=${STILL-1} EXPRS=$(tr -d '\n' < simul/$1.ex); export RULES=$S/simul/$1.rules
export NAMES=side,who,$(tr -d '\n ' < simul/$1.nm)
python3 $T/teamgen.py $D/chars
rep() { for i in $(seq 1 $2); do printf ' 300 %s' $1; done; }
if [ $2 = 0 ]; then a="Up 300 l 600 l"; elif [ $2 = s ]; then a="l 600 l 500 l"; else a="Down$(rep Right $(($2-2))) 300 l 500$(rep l $2 | sed "s,^ 300,,")"; fi
if [ $3 = 0 ]; then b="w 300 r 600 s 300 r"; elif [ $3 = s ]; then b="r 600 s 300 r 500 r"; else b="s$(rep a $(($3-2))) 300 r 600 s 500$(rep r $3 | sed "s,^ 300,,")"; fi
[ "$5" = 99 ] || sed -i "s/^\( *Time *= *\)[0-9-]*/\1$5/I" $D/data/mugen.cfg
cp $D/data/mugen1/fight.def $D/../fight.def.keep; [ -n "$MAXDRAW" ] && sed -i "s/^match.maxdrawgames *=.*/match.maxdrawgames = $MAXDRAW\r/I" $D/data/mugen1/fight.def; [ -n "$MATCHWINS" ] && sed -i "s/^match.wins *=.*/match.wins = $MATCHWINS\r/I" $D/data/mugen1/fight.def
[ -n "$ICONUP" ] && sed -i "s/^useiconupto *=.*/useiconupto = $ICONUP\r/I" $D/data/mugen1/fight.def
[ -n "$FPS" ] && sed -i "s/^GameSpeed = 60/GameSpeed = $FPS/" $D/data/mugen.cfg
k=ctrl+d; for i in $(seq 2 ${6:-1}); do k="$k 300 ctrl+d"; done
[ -n "$LOSE" ] && sed -i "s/^Team.LoseOnKO *=.*/Team.LoseOnKO = $LOSE\r/I" $D/data/mugen.cfg
if [ -n "$ARC" ]; then ACT="3000 Down 200 Down 200 l 2500 $a 800 l 1500 l ${W:-6500} $k $EXTRA ${4}000"; else ACT="3000 Down 200 Down 200 Down 200 l 2500 $a 600 $b 1000 Right 500 l ${W:-3500} $k $EXTRA ${4}000"; fi; ACT="$ACT" STEP=${STEP:-.2} bash $T/teamcap.sh $1 > simul/$1.log 2>&1
cp mugen.cfg.keep $D/data/mugen.cfg; cp $D/../fight.def.keep $D/data/mugen1/fight.def
python3 $T/teamread.py $S/cont/$1 > simul/$1.txt
