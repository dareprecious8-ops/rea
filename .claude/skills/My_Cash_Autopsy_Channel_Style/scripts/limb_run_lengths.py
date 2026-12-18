# Usage: python3 limb_run_lengths.py frame.png r:Y:X0:X1 c:X:Y0:Y1 ...  -> dark-pixel runs (start,end,width) along a row (r) or column (c); use to measure outline/limb stroke widths
import numpy as np, sys
from PIL import Image
im=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int)
def dark(p): return p.sum()<200
def runs_row(y,x0,x1):
    r=[];s=None
    for x in range(x0,x1):
        d=dark(im[y,x])
        if d and s is None:s=x
        if not d and s is not None:r.append((s,x-1,x-s));s=None
    return r
def runs_col(x,y0,y1):
    r=[];s=None
    for y in range(y0,y1):
        d=dark(im[y,x])
        if d and s is None:s=y
        if not d and s is not None:r.append((s,y-1,y-s));s=None
    return r
for spec in sys.argv[2:]:
    k,a,b,c=spec.split(':');a,b,c=int(a),int(b),int(c)
    print(spec, runs_row(a,b,c) if k=='r' else runs_col(a,b,c))
