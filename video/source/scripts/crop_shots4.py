from PIL import Image
import os
base = r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\assets\shots'
crops = {
 'before1': (560, 1420, 1400, 2040),
 'before2': (180, 1100, 1280, 1700),
 'before3': (140, 1100, 1420, 1740),
}
ims=[]
for k,(x1,y1,x2,y2) in crops.items():
    im=Image.open(os.path.join(base,k+'.jpg')).convert('RGB')
    c=im.crop((x1,y1,x2,y2)); c.save(os.path.join(base,k+'_crop.jpg'), quality=92); print(k,c.size)
    ims.append(c.resize((620,int(c.height*620/c.width))))
W=620; H=sum(i.height for i in ims)+16*len(ims)
sheet=Image.new('RGB',(W,H),(15,15,15)); y=0
for i in ims: sheet.paste(i,(0,y)); y+=i.height+16
sheet.save(r'C:\b\refvid\before_crops2.jpg', quality=90)
