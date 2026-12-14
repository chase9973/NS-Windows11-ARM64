from PIL import Image
im=Image.open(r'C:\b\refvid\bsod3_rot.jpg')
# crop bottom-left params area
c=im.crop((250,1200,900,1750))
c=c.rotate(90, expand=True)
c.save(r'C:\b\refvid\bsod3_params.jpg', quality=95)
print(c.size)
