#!/bin/bash
# zoomall.sh: the simulator against every camera capture kept (zoomcmp.sh), one line each; differences of 1 or 2 hundredths left out
S=/tmp/claude-0/s/542574617194/scratchpad; cd $S/tools
ls -d $S/cmp/zcam_*_* | sed 's/.*zcam_//' | xargs -P4 -I{} sh -c 'n={}; SKIPM=1 bash zoomcmp.sh ${n%%_*} ${n#*_} ${T:-120} >/dev/null 2>&1'
python3 - <<'P'
import re,glob
for f in sorted(glob.glob('/tmp/claude-0/s/542574617194/scratchpad/cmp/zcam_*_*/report.txt')):
    L=open(f).read().split('\n'); d={}; n=0
    for l in L[1:]:
        m=re.match(r' *(\d+)  (.*)',l)
        if not m: continue
        n+=1
        for a,x,y in re.findall(r'([^;]+?) M (-?[\d.]+) S (-?[\d.]+)',m.group(2)):
            if abs(float(x)-float(y))>2: d.setdefault(a.strip(' ;'),[]).append((int(m.group(1)),float(x),float(y)))
    print(f.split('/')[-2],n,'ticks','SAME' if not d else '; '.join('%s: %d, first %s, worst %.0f'%(a,len(v),v[0],max(abs(q[1]-q[2]) for q in v)) for a,v in d.items()))
P
