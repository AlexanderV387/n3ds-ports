# the title screen's pictures: with Imbabura's title, in 4:3, and with no title art
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S/run || exit 1
one() { mkdir -p $S/titles/$1; env $2 ASAN_OPTIONS=verify_asan_link_order=0 N3DS_SIM_HEAP=50331648 N3DS_SIM_SHOT=${3:-150} N3DS_SIM_SHOT_DIR=$S/titles/$1 DOLMEXICA_FRAMES=$((${3:-150}+10)) timeout 60 /home/user/imbabura/DolmexicaInfiniteSim --gtest_filter=ContinueHelperTest.ScreenTour > $S/titles/$1.log 2>&1; echo "$1 $?"; }
R=N3DS_SIM_ROMFS=/home/user/imbabura/3ds
one wide "$R" & one 43 "$R N3DS_SIM_TITLE_43=1" & one motif "X=1" & wait
