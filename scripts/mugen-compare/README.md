# Comparing Dolmexica with MUGEN 1.1, tick by tick

`cmp.sh CHAR STATE [DIST] [TICKS]` makes a test copy of a character (`t_p1`,
from `mktest.py`) that goes into STATE when the x button is pressed, at DIST
from a standing Kung Fu Man (`t_dummy`). Its `[Statedef -2]` writes the
expressions in `$EXPRS` to the clipboard every tick. The script then runs:

- MUGEN 1.1 under wine and Xvfb (`mugen-cap.sh`): it steps one tick at a time
  with Scroll Lock and reads the clipboard off the screen (`mugen_ocr.py`,
  the 3x5 debug font, glyphs in `glyphs.json`);
- the simulator with `DOLMEXICA_CLIPDUMP=1` (the clipboard lines on stderr).

`compare.py` lines both up by gametime from P1's first tick in STATE and
lists every value that differs. The paths at the top of `cmp.sh` (scratchpad,
MUGEN folder, simulator assets) must be adapted. Both engines use the stage
`black.def` (a copy of Kung Fu Man's stage header with nothing drawn: a
stage's background breaks the OCR). `SKIPM=1` reruns only the simulator, and
`SHIFT=n` forces the alignment.

## More options

- `DUMMY=guard`: P2 keeps control (and does not walk), so it can guard;
  `HOLD2=right` (or `down,right`) is what P2 holds all along (MUGEN keys
  from `mugen.cfg`, `PRISM_LINUX_HOLD2` in the simulator).
- `P1KEYS=right` (or `down,b`...): what P1 presses instead of x.
- `ANCHOR=N`: line up from P1's first tick in state N instead of STATE
  (a throw that connects at once goes straight to its 810).
- `TAG=_x`: output folder suffix, to keep several captures of one move.
- `regress.sh` reruns only the simulator on every capture listed in
  `regress.list` (character, state, distance, anchor or `-`, tag) and prints
  one summary line each; a capture made with its own `EXPRS` keeps them in
  `exprs.txt`.
- `DUMMYLIFE=50`: P2's life is kept at 50 until it is hit (a KO).
- `SIMTIME=43` (with `SKIPM=1`): the simulator's round time, as `Time` in
  MUGEN's `mugen.cfg`. With `SKIPM=1` each run has a folder of its own, so
  `regress.sh` runs four at once.
- `rounds.py FILE "$EXPRS"`: the end of a round, one line per change;
  `rs.py LOG...`: when RoundState changes in `simfight2.sh` logs;
  `slowmodel.py S`: the KO slowdown for a slow.time of S.
- MUGEN's motif here is `data/mugen1`: its `fight.def` is the one read, not
  `data/fight.def`. `stuckcap.sh`: how long a KOed one that never lies down
  in 5150 is waited for.
- `simfight2.sh C1 C2 LEVEL FRAMES OUT`: an AI fight in the simulator, for
  the crash and ASan regression.
- `zshake-states.cns`: the states added to a copy of Kung Fu Man (`zshake`)
  to measure a hit with a long shake into a custom get-hit state that moves.
