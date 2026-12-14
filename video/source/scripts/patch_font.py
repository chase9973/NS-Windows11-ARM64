p=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\scripts\make_slides.py'
s=open(p,encoding='utf-8').read()
s=s.replace("d.text((104, 654), '项目作者：秋实chasE  ·  HAC-001-01  ·  Mariko T210B01  ·  Iowa', font=F(22, mono=True), fill=C['dim'])",
            "d.text((104, 654), '项目作者：秋实chasE  ·  HAC-001-01  ·  Mariko T210B01  ·  Iowa', font=F(22), fill=C['dim'])")
s=s.replace("d.text((x + 24, 790), err, font=F(22, mono=True), fill=C['dim'])", "d.text((x + 24, 790), err, font=F(22), fill=C['dim'])")
open(p,'w',encoding='utf-8').write(s)
print('font fixed')
