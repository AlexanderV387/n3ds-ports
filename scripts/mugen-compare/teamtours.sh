#!/bin/bash
# teamtours.sh: Team Arcade lost and won and Team VS, from the title, in parallel; by Turns, or SIMUL=1 (the menu's default), or TAG=1
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S; A="60:down 70:down 80:down 90:down 100:a 220:a 260:a 270:a 300:right 320:a 330:a 400:right 420:a 440:a 460:a 470:a 480:a $EXTRA"
V="60:down 70:down 80:down 90:down 100:down 110:a 230:a 260:a 270:a 280:a 300:right 320:a 330:a 400:left 420:a 440:a 450:a 460:a 470:a 480:down 490:a 500:a 510:a 530:right 540:a 550:a 600:a 620:a"
seqs=$(seq -s, 600 60 ${N:-4000}); export DOLMEXICA_TEAM_TRACE=1
[ -n "$TAG" ] && { A="${A/220:a/195:down 205:down 220:a}"; A="${A/330:a/322:down 327:down 335:a}"; V="${V/230:a/210:down 220:down 230:a}"; V="${V/330:a/322:down 327:down 335:a}"; }
[ -n "$SIMUL$TAG" ] || { A="${A/220:a/200:down 220:a}"; A="${A/330:a/325:down 330:a}"; V="${V/230:a/215:down 230:a}"; V="${V/330:a/325:down 330:a}"; }
for x in ${@:-arcL vsW arcW}; do case $x in arcL) k=40:11; s=$A;; vsW) k=40:1212; s=$V;; arcW) k=40:2222; s=$A;; esac
DOLMEXICA_TEAM_KO=$k bash tools/teamtour.sh $x "$s" ${N:-4000} $seqs & done; wait
for x in ${@:-arcL vsW arcW}; do echo "== $x"; grep -a "next screen\|^round" team/$x.log | cut -c1-120; done
