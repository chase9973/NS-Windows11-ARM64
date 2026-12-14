from PIL import Image
import os
base = r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\assets\shots'
crops = {
 'before1': (760, 1500, 1740, 2080),
 'before2': (250, 1250, 1740, 1730),
 'before3': (250, 1100, 1740, 1730),
}
ims=[]
for k,(x1,y1,x2,y2) in crops.items():
    im=Image.open(os.path.join(base,k+'.jpg')).convert('RGB')
    print(k, im.size)
    c=im.crop((x1,y1,x2,y2))
    c.save(os.path.join(base,k+'_crop.jpg'), quality=92)
    ims.append(c.resize((700, int(c.height*700/c.width))))
W=max(i.width for i in ims); H=sum(i.height for i in ims)+20*len(ims)
sheet=Image.new('RGB',(W,H),(20,20,20)); y=0
for i in ims: sheet.paste(i,(0,y)); y+=i.height+20
sheet.save(r'C:\b\refvid\before_crops.jpg', quality=90)
print('sheet', sheet.size)
