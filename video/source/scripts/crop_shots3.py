from PIL import Image
import os
base = r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\assets\shots'
crops = {
 'before1': (340, 1400, 1740, 2170),
 'before2': (100, 1120, 1740, 1720),
 'before3': (100, 1030, 1740, 1760),
}
for k,(x1,y1,x2,y2) in crops.items():
    im=Image.open(os.path.join(base,k+'.jpg')).convert('RGB')
    c=im.crop((x1,y1,x2,y2)); c.save(os.path.join(base,k+'_crop.jpg'), quality=92); print(k,c.size)
