from PIL import Image
p=r'C:\Users\Administrator\.dsh\attachments\v1\objects\25\25d820c6ee1324da9ac33c6867451661c1aed3ac9e2abb7f7643bb6c4f814088'
im=Image.open(p).convert('RGB').rotate(180, expand=True)
im.save(r'C:\b\refvid\bsod3_rot.jpg', quality=95)
# crop top-right-ish where params are (after rotation params at bottom? save full)
print(im.size)
