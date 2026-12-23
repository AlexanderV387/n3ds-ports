import re,sys
def rd(f): return {int(m[1]):l for l in open(f,errors='replace') for m in [re.match(r'frame (\d+): eval',l)] if m}
a,b=rd(sys.argv[1]),rd(sys.argv[2])
for n in sorted(a):
    if n in b and a[n]!=b[n]:
        A=re.findall(r'\[([^\]]+)\] = (\S+)',a[n]);B=dict(re.findall(r'\[([^\]]+)\] = (\S+)',b[n])); print(n,[(k,v,B[k]) for k,v in A if B[k]!=v]); break
else: print('same',len(a),len(b))
