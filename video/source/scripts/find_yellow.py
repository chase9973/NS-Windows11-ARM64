from PIL import Image
import numpy as np, os
base = r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\assets\shots'
for k in ['before1','before2','before3']:
    im=np.asarray(Image.open(os.path.join(base,k+'.jpg')).convert('RGB')).astype(int)
    r,g,b=im[:,:,0],im[:,:,1],im[:,:,2]
    mask=(r>160)&(g>110)&(b<120)&((r-b)>70)&((g-b)>40)
    ys,xs=np.where(mask)
    print(k,'yellow px',len(xs), 'bbox', (int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())) if len(xs) else None)
