# Dolmexica test bench (simulator and MUGEN 1.1 in wine)

Scripts used to compare the Dolmexica 3DS port against MUGEN 1.1. The paths
inside point at the session scratchpad (`S=`); set it to wherever the bench
lives.

- `organize.py <incoming> <assets>`: copies every character (a `.def` with
  `[Files]`, `sprite` and `cmd`) to `assets/chars/<folder>` (adding
  `<folder>.def` when the def is named otherwise, as the simulator wants) and
  every stage folder's files to `assets/stages`. `assets` starts as the
  `assets` folder of Dolmexica Infinite 1.8.
- `simfight2.sh char1 char2 level frames out`: a CPU vs CPU fight in the
  simulator, evaluating triggers each frame (`EVALX`, `|`-separated).
- `sim-p1x.sh p1 p2 evals from frames out`: versus with the second player
  idle; the first presses x at frame 700 (`PRESS`), like the MUGEN hook.
- `mugen-ht.sh <mugen dir> <outdir> <p1> <p2> <steps>`: MUGEN 1.1 in wine
  (`Xvfb :99`, `Debug = 1` in `data/mugen.cfg`), presses x (key `l`) and
  pauses, then steps one frame at a time saving the screen. `DBG=1` points
  the debug display at P2.
- `kfmht-*-additions.txt`: what the `kfmht` test copy of KFM adds (the -1
  hook on x: stand behind the enemy, turn, state 210; the -2 clipboard
  with state, time, facing, x and the enemy's; P2 kept without control).

Wine must run with a clean environment:
`env -i HOME=/root PATH=/usr/bin:/bin DISPLAY=:99 WINEDEBUG=-all wine mugen.exe ...`.
