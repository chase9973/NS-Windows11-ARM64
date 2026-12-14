from PIL import Image
p=r'C:\Users\Administrator\.dsh\attachments\v1\objects\41\410849b89cacec58ad890993270fa40db719b1a8c4b95eb4cb3cd8803806e3d7'
im=Image.open(p).convert('RGB').rotate(180, expand=True)
im.save(r'C:\b\refvid\bsod2_rot.jpg', quality=92)
print(im.size)
