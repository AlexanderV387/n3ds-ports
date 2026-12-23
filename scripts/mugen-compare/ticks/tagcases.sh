S=/tmp/claude-0/s/542574617194/scratchpad; cd $S; t() { bash tools/teamsim.sh "$@" > /dev/null; }; export SHOTS=1
echo "RULES={'ta':[(10,'roundno=1','LifeSet|300')],'tb':[],'tc':[],'td':[],'te':[],'tf':[]}" > simul/t6.rules
Z=$S/simul/t0.rules
DOLMEXICA_TAG="300:-1,300:-2,600:-1,600:-2" t c1 ta/tb td/te $Z 1300 &
SECONDS_LIMIT=4 DOLMEXICA_TAG="400:1" t c2 ta/tb td/te $S/simul/t6.rules 1300 &
DOLMEXICA_TAG="300:1,700:1" DOLMEXICA_RESTART="312:round" t c3 ta/tb td/te $Z 900 &
DOLMEXICA_TAG="300:1,700:1" DOLMEXICA_RESTART="312:fight" t c3b ta/tb td/te $Z 900 & wait
DOLMEXICA_TAG="300:-1,600:-2,900:1" t c4 ta/tb td+te $Z 1500 &
DOLMEXICA_TAG="300:-1,600:-2,1400:-1" t c5 ta/tb td,te $Z 1900 &
DOLMEXICA_TAG="300:-1,600:-2" t c6 ta/tb td $Z 1300 &
SHOTS=305,315 DOLMEXICA_PANELS=0 DOLMEXICA_TOUCH="300:100" t c7 ta/tb td $S/simul/t6.rules 900 & wait
for f in c1 c2 c3 c3b c4 c5 c6 c7; do echo "$f $(grep -c 'SUMMARY\|ERROR: Add\|FAILED' team/$f.log2) faults"; done
