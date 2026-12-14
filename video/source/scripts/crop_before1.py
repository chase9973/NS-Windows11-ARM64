from PIL import Image
import os
base = r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\assets\shots'
im=Image.open(os.path.join(base,'before1.jpg')).convert('RGB')
c=im.crop((100,1400,1740,2170)); c.save(os.path.join(base,'before1_crop.jpg'), quality=92); print('before1',c.size)
