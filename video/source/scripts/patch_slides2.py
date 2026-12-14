p=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\scripts\make_slides.py'
s=open(p,encoding='utf-8').read()
s=s.replace("def header(im, section):", "def header(im, section, compact=False):")
s=s.replace("        x = 1136\n", "        x = 600 if compact else 1136\n", 1)
s=s.replace("    im = header(im, section)\n    im = title(im, title_text, sub, y=148, size=66, badge=badge)", "    im = header(im, section, compact=True)\n    im = title(im, title_text, sub, y=148, size=66, badge=badge)")
s=s.replace("    im = bg('red'); im = header(im, 1); im = footer(im, 1)", "    im = bg('red'); im = header(im, 1, compact=True); im = footer(im, 1)")
open(p,'w',encoding='utf-8').write(s)
# update footage start for gpu
p2=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\scripts\build_video.py'
s2=open(p2,encoding='utf-8').read()
s2=s2.replace("FOOT = {'cold_open': 40.0, 'hook': 36.0, 'gpu': 74.0, 'desktop': 42.0, 'cpu': 82.0}", "FOOT = {'cold_open': 40.0, 'hook': 36.0, 'gpu': 78.0, 'desktop': 42.0, 'cpu': 82.0}")
open(p2,'w',encoding='utf-8').write(s2)
print('patched')
