p=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\scripts\build_video.py'
s=open(p,encoding='utf-8').read()
s=s.replace("concat.append(\"file 'videos/seg%02d.mp4'\" % i)", "concat.append(\"file 'seg%02d.mp4'\" % i)")
s=s.replace("open(os.path.join(BASE, 'videos', 'concat.txt'), 'w', encoding='utf-8').write", "open(os.path.join(BASE, 'videos', 'list.txt'), 'w', encoding='utf-8').write")
s=s.replace("'-i', 'videos/concat.txt'", "'-i', 'videos/list.txt'")
open(p,'w',encoding='utf-8').write(s)
print('patched build script')
