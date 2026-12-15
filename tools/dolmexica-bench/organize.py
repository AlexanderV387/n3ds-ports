import os, sys, shutil, re
inc, out = sys.argv[1], sys.argv[2]
chars = os.path.join(out, 'chars'); stages = os.path.join(out, 'stages')
os.makedirs(chars, exist_ok=True); os.makedirs(stages, exist_ok=True)
def sections(path):
    try: t = open(path, encoding='latin-1').read().lower()
    except Exception: return set(), ''
    return set(re.findall(r'^\s*\[([^\]]+)\]', t, re.M)), t
for top in sorted(os.listdir(inc)):
    tp = os.path.join(inc, top)
    if not os.path.isdir(tp): continue
    for root, dirs, files in os.walk(tp):
        if 'backup' in root.lower(): continue
        for f in files:
            if not f.lower().endswith('.def'): continue
            p = os.path.join(root, f); secs, t = sections(p)
            if 'files' in secs and re.search(r'^\s*sprite\s*=', t, re.M) and re.search(r'^\s*cmd\s*=', t, re.M):
                folder = os.path.basename(root)
                dst = os.path.join(chars, folder)
                if not os.path.exists(dst):
                    shutil.copytree(root, dst)
                    print('char', folder, '<-', f)
                want = os.path.join(dst, folder + '.def')
                if not os.path.exists(want) and os.path.dirname(p) == root:
                    # only the def named like the folder or the first one found
                    shutil.copy(p, want); print('   def copy', folder + '.def', '<-', f)
            elif 'stageinfo' in secs or 'bgdef' in secs:
                for g in os.listdir(root):
                    s = os.path.join(root, g)
                    d = os.path.join(stages, g)
                    if os.path.isfile(s) and not os.path.exists(d): shutil.copy(s, d)
                    elif os.path.isdir(s) and not os.path.exists(d): shutil.copytree(s, d)
                print('stage', f, 'from', os.path.relpath(root, inc))
