#!/usr/bin/env python3
"""cmplay.py WINDOW NAME TICKS OUTDIR: plays cm/NAME.keys in a paused MUGEN,
one tick each, a picture of the clipboard after each.

Keys arriving while it is paused are lost: the step has to come first. Wine
presses Scroll Lock itself, right before the next key, when that key's state
says the lock changed: so every step is a key event with the lock's bit the
other way (F13, which MUGEN does not know, when no key changes)."""
import subprocess, sys, time
from Xlib import X, XK, display
from Xlib.protocol import event
from PIL import Image
S = '/tmp/claude-0/s/542574617194/scratchpad'
win, name, n, out = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4]
d = display.Display(); root = d.screen().root; w = d.create_resource_object('window', win)
code = lambda k: d.keysym_to_keycode(XK.string_to_keysym(k))
K = {k: code(v) for k, v in dict(U='Up', D='Down', L='Left', R='Right', a='comma', b='period', c='slash', x='l', y='semicolon', z='apostrophe', s='Return').items()}
NONE = code('F12') if len(sys.argv) < 6 else code(sys.argv[5])
MOD = X.Mod3Mask
def send(code, down, state):
    (w.send_event)((event.KeyPress if down else event.KeyRelease)(time=X.CurrentTime, root=root, window=w, same_screen=1, child=X.NONE,
        root_x=0, root_y=0, event_x=0, event_y=0, state=state, detail=code), propagate=True)
ev = {}
for l in open(f'{S}/cm/{name}.keys'):
    a, b = l.strip().split(':'); ev[int(a)] = frozenset(x for x in b.split(',') if x)
held = frozenset(); lock = 0; shots = []
for k in range(n):
    lock ^= MOD
    new = ev.get(k, held); sent = 0
    for x in sorted(held - new): send(K[x], 0, lock); sent = 1
    for x in sorted(new - held): send(K[x], 1, lock); sent = 1
    if not sent: send(NONE, 0, lock)
    held = new
    d.flush(); d.sync(); time.sleep(0.075)
    shots.append(root.get_image(0, 697, 1024, 71, X.ZPixmap, 0xffffffff).data)
for k, s in enumerate(shots):
    Image.frombytes('RGB', (1024, 71), s, 'raw', 'BGRX').save(f'{out}/f{1000+k}.png')
