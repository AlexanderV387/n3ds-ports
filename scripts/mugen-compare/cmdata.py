"""The captures of cmcap.sh: load(NAME) -> [(held set, active set or None)] by tick."""
import sys
sys.path.insert(0, '/tmp/claude-0/s/542574617194/scratchpad/tools')
from cmcheck import rows, script, S
import cmgen
C = cmgen.commands()
NAMES = ['|'.join(a) + ('' if t == 15 else ' t%d' % t) + ('' if b == 1 else ' b%d' % b) for a, t, b in C]
def load(name, ext='.m'):
    m = rows(S + name + ext); s = script(name, len(m)); out = []
    for k, (r, h) in enumerate(zip(m, s)):
        good = r[1] == m[0][1] + k and len(r) == len(m[0])
        out.append((h, {10 * i + j for i, v in enumerate(r[3:]) for j in range(10) if v >> j & 1} if good else None, r[2]))
    return out
