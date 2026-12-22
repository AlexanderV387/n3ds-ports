#!/usr/bin/env python3
"""Scroll Lock as the modifier Mod3 (Wine then follows its state)."""
from Xlib import X, XK, display
d = display.Display(); m = [list(x) for x in d.get_modifier_mapping()]; c = d.keysym_to_keycode(XK.XK_Scroll_Lock)
for r in m:
    while c in r: r[r.index(c)] = 0
m[5] = [c] + [0] * (len(m[5]) - 1); print('scroll', c, 'mapped', d.set_modifier_mapping(m)); d.sync()
import sys, time; sys.stdout.flush(); time.sleep(60)  # the server forgets it with no clients left
