"""teamread.py DIR: the clipboard's values of each picture of teamcap.sh (its lower left), a line when something but the time changes"""
import sys,glob,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mugen_ocr as o
from PIL import Image
t=json.load(open(o.GLYPHS)); last=None
names=['side','who','time','round','state','life','max','pow','rexist','id','v1','v59','fv1','turns','single','simul','partn','enemy','mover','win','stateno','enid','p3tb','pal']
names=os.environ.get('NAMES','').split(',') if os.environ.get('NAMES') else names
print('img  '+' '.join(names))
for f in sorted(glob.glob(sys.argv[1]+'/*.png')):
  im=Image.open(f).convert('RGB').crop((0,660,700,800)); rows=[]
  for b in o.bands(im):
    if len(b)!=5: continue
    x=o.decode(b,t)
    if x and x.strip():
      try: rows.append([int(v) for v in x.split()])
      except ValueError: pass
  if len(rows)<2: continue
  v=rows[-2]+rows[-1]; k=v[:2]+v[3:]
  if k!=last: print(os.path.basename(f)[:-4],' '.join('%*d'%(len(n),x) for n,x in zip(names,v)))
  last=k
