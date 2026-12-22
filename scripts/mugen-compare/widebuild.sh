# widebuild.sh: $S/sim_wide, the simulator with the 3DS's width (40 px a side)
S=/tmp/claude-0/s/542574617194/scratchpad; cd /home/user/imbabura
make -f Makefile.sim -n -W stage.cpp > $S/widebuild/cmds
grep -- "-c" $S/widebuild/cmds | grep stage.cpp | head -1 | sed "s#-c #-DDOLMEXICA_TEST_SIDE_MARGIN=40 -c #; s#-o [^ ]*stage.o#-o $S/widebuild/stage.o#; s#-MF [^ ]*#-MF $S/widebuild/stage.d#" | bash
grep -- "DolmexicaInfiniteSim" $S/widebuild/cmds | tail -1 | sed "s#\([^ ]*/\)\?\bstage\.o#$S/widebuild/stage.o#; s#-o [^ ]*DolmexicaInfiniteSim#-o $S/sim_wide#" | bash
ls -la $S/sim_wide
