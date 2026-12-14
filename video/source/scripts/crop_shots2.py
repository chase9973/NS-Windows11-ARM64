from PIL import Image
import os
base = r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\assets\shots'
crops = {
 'before1': (540, 1440, 1740, 2120),
 'before2': (250, 1160, 1740, 1700),
 'before3': (250, 1060, 1740, 1730),
}
for k,(x1,y1,x2,y2) in crops.items():
    im=Image.open(os.path.join(base,k+'.jpg')).convert('RGB')
    c=im.crop((x1,y1,x2,y2)); c.save(os.path.join(base,k+'_crop.jpg'), quality=92); print(k,c.size)
