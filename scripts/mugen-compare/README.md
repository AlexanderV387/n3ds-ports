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
