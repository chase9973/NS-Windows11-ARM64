import re
p=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\scripts\make_slides.py'
s=open(p,encoding='utf-8').read()
# 1) badge at fixed top-left position below header instead of after sub
old="""        if badge:
            d.rounded_rectangle([128, yy + 6, 128 + F(22, True).getlength(badge) + 44, yy + 46], radius=20, fill=C['red'] + (40,), outline=C['red'] + (160,), width=1)
            d.text((150, yy + 14), badge, font=F(22, True), fill=C['red'])"""
new="""        if badge:
            d.rounded_rectangle([128, 88, 128 + F(22, True).getlength(badge) + 44, 128], radius=20, fill=C['red'] + (40,), outline=C['red'] + (160,), width=1)
            d.text((150, 96), badge, font=F(22, True), fill=C['red'])"""
if old not in s: raise SystemExit('badge block missing')
s=s.replace(old,new,1)
# 2) gpu_stack: 4 lines each, taller cards
old2="""    im = card(im, 96, 560, 840, 260, 'KMD 状态（实测）', ['HardwareStage = 0x13A', 'PanelStatus = 0', 'GPU 729.6MHz / 800mV', 'StartGateStatus = 0 · BootPermitStatus = 0'], C['cyan'], tag='KMD', body_size=26, mono=False)
    im = card(im, 980, 560, 844, 260, '为什么不能省', ['只有 KMD：DWM 无 UMD，黑屏', '缺 NVK：tgd3d 没有 Vulkan 后端', '缺 native submit：NVK 无法原生提交', '缺 UMD/ICD 注册：DWM 找不到用户态'], C['red'], tag='WHY', body_size=25)
    im = card(im, 96, 870, 1728, 80, '验证顺序：先看 KMD 状态，再看 UMD/ICD 注册，最后看 DWM 实际合成', None, C['dim'], title_size=24, fill=(8, 14, 26))"""
new2="""    im = card(im, 96, 560, 840, 280, 'KMD 状态（实测）', ['HardwareStage = 0x13A', 'PanelStatus = 0  ·  GPU 729.6MHz / 800mV', 'StartGateStatus = 0', 'BootPermitStatus = 0'], C['cyan'], tag='KMD', body_size=25, mono=False)
    im = card(im, 980, 560, 844, 280, '为什么不能省', ['只有 KMD：DWM 无 UMD，黑屏', '缺 NVK：tgd3d 没有 Vulkan 后端', '缺 native submit：NVK 无法原生提交', '缺 UMD/ICD 注册：DWM 找不到用户态'], C['red'], tag='WHY', body_size=24)
    im = card(im, 96, 880, 1728, 76, '验证顺序：先看 KMD 状态，再看 UMD/ICD 注册，最后看 DWM 实际合成', None, C['dim'], title_size=24, fill=(8, 14, 26))"""
if old2 not in s: raise SystemExit('gpu_stack block missing')
s=s.replace(old2,new2,1)
# 3) joycon_fix code font smaller
s=s.replace("im = card(im, 96, 330, 780, 410, 'WinX ASL 原样', code_lines, C['amber'], tag='ASL', title_size=27, body_size=26, mono=True)",
            "im = card(im, 96, 330, 780, 400, 'WinX ASL 原样', code_lines, C['amber'], tag='ASL', title_size=27, body_size=23, mono=True)")
open(p,'w',encoding='utf-8').write(s)
print('patched slides script')
