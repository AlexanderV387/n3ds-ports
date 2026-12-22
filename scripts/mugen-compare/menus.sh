# the menus' pictures (select, options twice, versus): Imbabura's backgrounds
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S/runsel || exit 1
export DOLMEXICA_ALLOW_MINUS=1 N3DS_SIM_ROMFS=/home/user/imbabura/3ds ASAN_OPTIONS=verify_asan_link_order=0 N3DS_SIM_HEAP=${HEAP:-100331648}
B=${BIN:-/home/user/imbabura/DolmexicaInfiniteSim}
one() { mkdir -p $S/titles/$1; rm -f $S/titles/$1/*.ppm; N3DS_SIM_SHOT_DIR=$S/titles/$1 timeout 110 $B --gtest_filter=ContinueHelperTest.$2 > $S/titles/$1.log 2>&1; echo "$1 $? $(grep -c 'next screen' $S/titles/$1.log) screens, $(grep -c 'ERROR: Add\|SUMMARY' $S/titles/$1.log) faults"; }
PRISM_LINUX_SCRIPT="60:right;64:none;150:a;154:none;200:right;204:none;230:a;234:none;" DOLMEXICA_FRAMES=330 N3DS_SIM_SHOT=50,140,220,320 one sel SelectScreen &
PRISM_LINUX_SCRIPT="60:up;64:none;70:up;74:none;80:up;84:none;100:a;104:none;200:b;204:none;400:a;404:none;500:b;504:none;600:up;604:none;" DOLMEXICA_FRAMES=640 N3DS_SIM_SHOT=180,480,630 one opt ScreenTour &
PRISM_LINUX_SCRIPT="60:a;64:none;200:a;204:none;320:b;324:none;" DOLMEXICA_FRAMES=520 N3DS_SIM_SHOT=180,300,500 one arc ScreenTour &
DOLMEXICA_CHAR1=kfm DOLMEXICA_CHAR=Mileena N3DS_SIM_SHOT=55 one vs VersusScreen &
wait
