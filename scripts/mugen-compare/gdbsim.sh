#!/bin/bash
# gdbsim.sh: the simulator (as BIN in teamsim.sh) under gdb, a backtrace where it exits or aborts
exec gdb -q -batch -ex "set breakpoint pending on" -ex "break exit" -ex "break _exit" -ex run -ex "bt 25" --args /home/user/imbabura/DolmexicaInfiniteSim "$@"
