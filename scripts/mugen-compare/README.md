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

## By pictures: explods, sparks, after images, colors, the camera

A copy of Kung Fu Man (`t_xp`, by `xpchar.py`) with plain coloured sprites
goes to state 5555 on x; one picture a tick is taken in MUGEN (640x480) and
in the simulator, and the colours' boxes are compared.

- `xpgen.py`, `xpgen2.py`: write the batteries' states (`$S/xp/NAME.cns`);
  what follows a `;;-2` line goes in Statedef -2. `states/` has those written
  by hand (`e1`, `ed`/`ee` ReversalDef's spark, `cam` the camera).
- `xpcap.sh NAME [ticks]`: MUGEN's pictures. One capture at a time.
- `xpsim.sh NAME [ticks]`: the simulator's, then `xpcmp.py NAME` (or `CMP=`
  another). `xpall.sh`: every battery again in the simulator.
- `xpcol.py`: the after images' batteries, by columns; `aicol.py`/`aicmp.py`:
  the colours along each trail; `palcmp.py`: PalFX's, tick by tick.
- `camcmp.sh STATE...`: `camerapos` while P1 moves as `states/cam.cns` says
  (the character `zcam`); `camsim.sh`: the simulator again. `states/camfit.py`
  fits the smoothing's numbers.
- `menus.sh`, `title.sh`: the menus' pictures in the simulator.
- `xpgen3.py`: the pieces the later batteries are written with; `f34.py`,
  `f5.py`, `f678.py`, `f1011.py` and `fxgen.py` write explods' binding, those
  of helpers, `space`, the common sparks and effects. `fxpatch.py`: the
  coloured `fightfx`. `fxcmp.py NAME X0,Y0,X1,Y1...`: whole pictures by area.
- `sheet.py NAME x0,y0,x1,y1 from,to,step offset`: a contact sheet, MUGEN's
  over the simulator's. `loadcheck.sh NAME`: MUGEN's error, if it has one.

## The camera's zoom (MUGEN 1.1)

The character `zcam` (`states/zcam.cns`) shows the camera's triggers on its
clipboard while it moves; `states/stages/` has the stages (`zoomin`,
`zoomout`, `tensionhigh`, `tensionlow`, `zoomb`/`zoomn` with coloured
backgrounds, by `zoombg.py`), for both `stages` folders. Alpine Train's case is
a black copy with its numbers: 1280x720, zoomout .65, zoomin 1.15,
tensionhigh and tensionlow 200.

- `zoomcmp.sh STATE STAGE [ticks]`: MUGEN's and the simulator's, value by
  value (`SKIPM=1`: the simulator only; `EXPRS=`: other triggers).
- `zoomall.sh`: the simulator against every capture there is.
- `zoommodel.py`: the model of the camera the engine follows.
- `STAGE=zoomb xpcap.sh za`, `xpsim.sh za`, `shiftcmp.py za`: the backgrounds
  and explods under zoom (`za` to `zd`; MUGEN's pictures come a tick later).

- `zoomwin.py`: the stages `zoomw` to `zoomw12` and their batteries (`zw` to
  `ti`): `window`, `maskwindow`, `xscale`, `scalestart`, `scaledelta`,
  parallax. `winall.sh`: all of them in the simulator. `runcmp.py NAME TICKS`
  and `trap.py NAME TICKS`: the colours' runs, and a parallax's two sides.
- `reflstage.py`, `reflsee.py`: a stage's reflection at three intensities.
- `shadowstages.py`: the stages for the shadows (`refls`, `reflc`, `sha` to
  `she`, `shg`). `rgcmp.py NAME ["LABELS" SKIP]`: the colors of the sprite, its
  reflection and its shadow for each transparency (`states/rg.cns`), each
  `shadow` value (`sh.cns`), and noshadow, invisible and projectiles
  (`si.cns`), MUGEN's and the simulator's.
- `corners.py PNG`: the corners of the colored quads; `fit3d.py`: the turns in
  depth (`states/ya.cns`, `yb.cns`) against each order, sign and distance.
- `stagecmp.sh STAGE...`: real stages, two builds of the simulator (`sim_g19`
  the old one). `widebuild.sh`: `sim_wide`, the simulator with the 3DS's
  width; `combo.sh A B OUT`: pictures of a fight's first combo with it.

## Hits without a shake, and the continue screen

- `npstates.py` adds the states to `zshake`; `np.sh STATE TICKS` compares one
  with MUGEN, `npsim.sh` all with the simulator only.
- `contchar.py CHARSDIR`: `t_cont`, which dies at once as player 1.
  `ACT="ms key ms key..." contcap.sh OUT`: MUGEN's arcade from the title with
  it, in pictures; `contrec.sh OUT MOTIF W H`: the same recorded at 60 fps.
  `contsim.sh OUT SCRIPT FRAMES SHOTS`: the simulator's (in `$S/runcont`, a
  run folder with `t_cont` and `kfm` in its `select.def`).

## Teams (Turns, Simul and Tag)

- `teamgen.py CHARSDIR...`: `ta` to `tf`, copies of Kung Fu Man that show who
  they are and what the triggers say, and fall when `RULES` says.
- `teamrun.sh OUT N1 N2 "LIVES" "TICKS"`: a Team VS fight in MUGEN, read from
  its pictures (`teamcap.sh`, `teamread.py`; `teamvs.keys`: the keys of one).
  `teamsim.sh OUT "ta,ta" "td,td" RULESFILE FRAMES`: the same in the simulator
  (`SECONDS_LIMIT`: a time over; `BIN=gdbsim.sh`: a backtrace where it ends).
- `teamreal.sh OUT "A,B" "C,D" KO FRAMES`: real characters, with the memory
  after each change. `teamtour.sh`, `teamtours.sh`: Team Arcade, lost and won,
  and Team VS from the title, by Turns or with `SIMUL=1` or `TAG=1`. In the simulator's
  scripts `"ta,tb"` is a Turns team, `"ta+tb"` a Simul one and `"ta/tb"` a Tag one (not in MUGEN), where
  `DOLMEXICA_TAG="300:1,700:-2"` has side 1 change at frame 300 and side 2's
  fighting member fall at 700.
- `simul/one.sh OUT N1 N2 SECS TIME CTRLDS`: a fight in MUGEN with each side
  alone (`0`), Simul (`s`) or by Turns (2 to 4), what falls and when in
  `simul/OUT.rules`, what is shown in `OUT.ex` and its columns in `OUT.nm`;
  `LOSE=1` Team.LoseOnKO, `ARC=1` Team Arcade, `LIVES="ta=500"` each one's
  life, `TRIGGERS=simul/OUT.tr` conditions, one a line, shown as they turn true
  (kg, kh: what a player that is not there reads as). Read with `teamread.py`
  and `simul/uniq.py` (only the pictures where something changes).

## Scenes tick by tick (`ticks/`)

Two copies of Kung Fu Man do what a list of rules says at each tick after
RoundState 2 (`NAME.rules`: tick, condition, controller; whole statedefs can
be added in a last rule). MUGEN 1.1 is stepped a tick at a time and both
players' values (position, state, animation, life, power) and the camera's are
read from its screen; the simulator writes the same ones.

- MUGEN: `FAST=1 EXTRA="1500 l 1200 step:200" LANE=1 simul/one.sh NAME 0 0 0 99 3`
  (200 ticks; `LANE=2`: a second MUGEN at the same time; `STILL=`: the players
  keep control). `ticks/real.sh "NAME LANE TICKS"...` tries again when it lost
  the keys. `NAME.txt` are its numbers, here for the scenes there are.
- `clip.sh NAME FRAMES`: the simulator's. `tick.py NAME STATE`: every tick
  that differs, from player 1's first in STATE (`TOL=2`: hundredths of a pixel).
- `ticks.sh`: all the scenes again in the simulator, in a few seconds. In `w1`
  both hit each other, `w2` and `w4` are KOs, `s1` and `s2` hits and a throw,
  `j1` and `j2` jumps, `t1` crossing over and turning, `q3` the screen's sides,
  `u1` and `u2` guarding (`PRISM_LINUX_HOLD2=right`), `k1t` a sweep (`k1` in
  the script), `v1` ChangeState's anim. A power 10 higher in some is a key of
  the capture; an enemy time off by one, the intro's.
- Simul (`m1`, `m3`: each of the four jumping in turn, still or attacking;
  `m4`: across the screen): MUGEN with `W=4500 simul/one.sh NAME s s 0 99 2`,
  the simulator with `WHO=N clip4.sh NAME FRAMES`, N the player MUGEN showed.
  Before their first tick the players walk at random: x can start elsewhere.
  `camy5.py`: the camera's steps with four.
- `snd.py`: the sounds in a recording of MUGEN's audio (pulseaudio's null
  sink), against the keys sent.
- `pairs.py`, `pair.py`: pictures, MUGEN's over the simulator's. `camx.py`,
  `camy.py`, `camy3.py`: the camera's models against MUGEN's numbers.
  `dust.py`, `guardstart.py`, `ai.py`: the sliding dust, guarding's start, the
  after images. `tagcases.sh`: Tag's special cases.

## The commands (.cmd)

A copy of Kung Fu Man (`t_cm`, by `cmgen.py`) with a list of commands shows
on its clipboard, each tick, which are active. MUGEN is stepped a tick at a
time (Scroll Lock) with a script of keys; the simulator plays the same one.
Data in `$S/cm`; `commands/` has the lists, the keys and what each capture
used: `NAME.keys`, `NAME.cmds` (its list, `commands.txt` if none) and
`NAME.extra` (controllers added to Statedef -2: turns, hits, pauses).

- `cmgen.py CHARSDIR...`: makes the character (`CMDS=` the list, `EXTRA=`
  the controllers, `COL3=` the third value shown).
  `cmgen.py --script NAME SEED TICKS`: random keys.
- `cmcap.sh NAME TICKS`: MUGEN's, into `cm/NAME.m` (560 ticks at most, about
  a minute). `cmplay.py` sends the keys, `scrollmod.py` keeps Scroll Lock
  mapped, `cmcheck.py` lists the keys MUGEN lost.
- `cmsim.sh NAME...`: the same in the simulator, against `cm/NAME.m`
  (`cmcmp.py`): each command, tick by tick.
- `cmtok.py`, `cmmod.py NAMES`: the model of MUGEN's reading the engine
  follows, against the captures. `cmshow.py`, `cmview.py`: a look at them.

## The sounds (`sound/`)

MUGEN's audio recorded, against the simulator's (it runs the 3DS's own sound
code on a simulated DSP; `N3DS_SIM_SOUND=FILE` writes what it plays: 44100 Hz,
stereo, 16 bits, no header).

- `sndgen.py`: makes `t_snd`, Kung Fu Man with pure tones as sounds, so that
  each sound's volume on each side can be read by its frequency.
- `batteries.py`: the cases, by slots of time (PlaySnd's parameters, places,
  helpers, hits, KO, rounds, characters with their own [Data] volumescale...).
  States start 100 ticks into the round: MUGEN puts the players back into state
  0 when it gives them control.
- `sndcap.sh NAME [LANE]`: battery NAME in MUGEN 1.1, into `NAME.m`. Needs
  pulseaudio on `/tmp/pulse-mug` (`pulseaudio --exit-idle-time=-1 -n -L
  "module-native-protocol-unix socket=/tmp/pulse-mug auth-anonymous=1"`); a null
  sink per lane, so three can record at once. `GW` (GameWidth), `PW`
  (PanningWidth), `WC` (WavChannels), `RN` (rounds), `STAGE`, `P2`, `OUT`.
- `sndsim.sh NAME`: the same in the simulator, into `NAME.s`.
- `tab.py NAME [FILE] [REF]`: slot by slot, when each tone starts, its ticks and its
  volume left/right (1: a plain sound in the center, 2610 in MUGEN).
  `tones.py`, `raw.py`: the tones without slots.
- `sysgen.py IN OUT`: a .snd (common.snd, fight.snd) with tones instead.

## Others

- `roundend/gen.py ROOT...`, `roundend/cap.sh LANE N SECONDS`: `t_rw1` to
  `t_rw4`, KOed ones who never lie in state 5150 (and a winner without
  control): MUGEN 1.1 starts the win poses 990 ticks after the KO, so does the
  engine. `var(50)`, `var(51)`, `var(52)`: the KO, RoundState 4, the pose.
- `roundend/kyouki.py ROOT...`, `R=ROUNDS roundend/kycap.sh LANE P2 SECONDS NAME`:
  the same with New Kyouki's own 8900 (`t_ky`), read off the screen by eye. In
  the simulator: `DOLMEXICA_CLIPDUMP=1 DOLMEXICA_ALLOW_MINUS=1`.
- `bigalloc.cpp` (`g++ -fPIC -shared`, `LD_PRELOAD`): who asks `operator new`
  for 256 KB and more in the simulator.

## Many fights at once (`campaign/`)

Real characters, both played by the CPU, with the console's memory, looking for
closed games, rounds that never end and players stuck in a state.

- `one.sh OUT P1 P2 STAGE SEED FRAMES`, `all.sh [LIST] [FLAG]` (four at a time):
  the 72 fights of `list.txt`, about six minutes. The simulator is a copy at
  `$S/sim_camp`. Names with `-` need `DOLMEXICA_ALLOW_MINUS=1` (set there).
- `teams.sh OUT TEAM1 TEAM2 STAGE SEED FRAMES` (`a,b` Turns, `a+b` Simul, `a/b`
  Tag), `chain.sh OUT "p1/p2,p1/p2"` (several fights in one run): `m.list`.
- `ana.py`: what looks wrong in each fight (over 900 ticks in a state, long
  waits after the KO, no life lost for long). `seg.py FIGHT A B`: the states
  between two frames. `div.py A B`: where two runs part.
- `eve.sh OUT "p1/p2,p1/p2" [FRAMES]`: the select screen and fights in turn
  (`f8.txt`: eight as in a player's log), the heap laid out as the console's
  (`N3DS_SIM_HEAP_PIECES=1`), its biggest free piece printed at each screen.
  `left.py OUT N`: what the Nth fight left in the heap, by who made it (run it
  with `N3DS_SIM_TRACK=1`); `walls.py OUT N`: what stands between the big free
  pieces.

## Memory in pieces (`hardmem/`)

The simulator refuses big blocks as a broken up heap would:
`N3DS_SIM_NOROOM_MIN=BYTES` (this big and more), `N3DS_SIM_NOROOM_FROM=N` (from
the Nth on), `N3DS_SIM_NOROOM_ONE=N` (only the Nth).

- `all.sh`: heavy fights with every block over 128 KB, 256 KB, 512 KB and 1 MB
  refused; `long.sh`: seven more, 3000 frames each, over 128 KB.
- `round.sh NAME P1 P2 STAGE`: one request of each kind refused at a time.
- `fatal.py`: who asked for the block that closed the game; `sites.py`: who
  asks for big ones.

## The console's own build in an emulator (`emulator/`)

`front.c` runs Azahar's libretro core with no screen (software renderer, frames
saved as `.ppm`): `shot.sh SECONDS FRAMES EVERY`. The virtual SD is
`save/Azahar/sdmc/3ds/dolmexica/`, with a copy of the game's folder;
`autostart.txt` there starts a fight or the select screen. `lower.py ASSETS`
links the files whose name's case is not the one asked for (the host minds it,
the console's SD does not). Only for whether it starts and its logic: a fight
goes at some 3 frames a second.
