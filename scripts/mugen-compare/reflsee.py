import numpy as np,sys,glob
from PIL import Image
from collections import Counter
S='/tmp/claude-0/s/542574617194/scratchpad/'
for f,box in ((S+sys.argv[1]+'.png',(slice(402,440),slice(300,640))),):
    a=np.array(Image.open(f).convert('RGB')).astype(int)
    print(f[-10:],[(tuple(map(int,k)),v) for k,v in Counter(map(tuple,a[box].reshape(-1,3))).most_common(12)])
