from PIL import Image
p=r'C:\Users\Administrator\.dsh\attachments\v1\objects\25\25d820c6ee1324da9ac33c6867451661c1aed3ac9e2abb7f7643bb6c4f814088'
im=Image.open(p)
c=im.crop((1450,60,1774,340)).rotate(90, expand=True)
c=c.resize((c.width*2,c.height*2))
c.save(r'C:\b\refvid\bsod3_params2.jpg', quality=95)
print(c.size)
