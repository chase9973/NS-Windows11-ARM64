import json, os, re
BASE=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video'
# narration
p=os.path.join(BASE,'scripts','narration.json')
d=json.load(open(p,encoding='utf-8'))
segs=[s for s in d['segments'] if s['id']!='disclaimer']
for s in segs:
    if s['id']=='tools':
        s['text']='也感谢 MSVC、LLVM-MinGW、Rust、WDK 这些工具链，感谢 DeepSeek 的 AI 协作，以及所有开源贡献者。'
# insert author after tools
idx=[i for i,s in enumerate(segs) if s['id']=='tools'][0]
segs.insert(idx+1, {'id':'author','section':3,'slide':'author','footage':None,'text':'本项目由 秋实 发起、实现并完成测试。'})
d['segments']=segs
json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=2)
print('segments', len(segs), [s['id'] for s in segs])

# slides
p2=os.path.join(BASE,'scripts','make_slides.py')
s=open(p2,encoding='utf-8').read()
s=s.replace("'EXPERIMENTAL  ·  非官方项目  ·  自担风险'", "'EXPERIMENTAL  ·  非官方项目'")
s=s.replace("'HAC-001-01  ·  Mariko T210B01  ·  Iowa  ·  EXPERIMENTAL'", "'项目作者：秋实chasE  ·  HAC-001-01  ·  Mariko T210B01  ·  Iowa'")
s=s.replace("('所有测试与反馈者', ['以及每一位开源贡献者', '你们让无人区有了路'], C['red'])", "('项目作者 · 秋实chasE', ['项目发起 / 实现 / 整合', 'Switch V2 × Windows 11 ARM64'], C['red'])")
s=s.replace("('验证与素材', ['Switch V2 实机测试', '本地实拍素材与调试截图', '多轮启动/驱动状态验证'], C['green'])", "('素材与制作', ['Switch V2 实机实拍', '本地素材与调试截图', 'Python · ffmpeg · PIL 合成'], C['green'])")
s=s.replace("'人负责拍板、验证与整合'", "'秋实chasE 拍板、验证与整合'")
s=s.replace("'更多游戏、外设与长时间稳定性测试；2.4GHz / 2.6GHz 档位建议'", "'更多游戏/外设兼容与长时间稳定性验证；2.4GHz / 2.6GHz 档位建议'")
# end slide: author + remove 自担风险
old_end="""        d.text((960, 790), 'Experimental  ·  非官方项目  ·  自担风险', font=F(23), fill=C['dim'], anchor='mm')
        d.text((960, 840), 'Standing on the shoulders of open source.', font=F(24, mono=True), fill=C['dim'], anchor='mm')"""
new_end="""        d.text((960, 772), '项目作者：秋实chasE', font=F(30, True), fill=C['text'], anchor='mm')
        d.text((960, 820), 'Experimental  ·  非官方项目', font=F(23), fill=C['dim'], anchor='mm')
        d.text((960, 868), 'Standing on the shoulders of open source.', font=F(24, mono=True), fill=C['dim'], anchor='mm')"""
if old_end not in s: raise SystemExit('end block missing')
s=s.replace(old_end,new_end,1)
# add author slide before build calls
author_fn = '''
def s_author():
    im = bg('amber'); im = header(im, 3); im = footer(im, 21)
    im = title(im, '项目作者', '从驱动适配，到最终整合与测试', badge='AUTHOR')
    def f(d):
        d.text((100, 350), '秋实chasE', font=F(118, True), fill=C['text'])
        d.text((106, 512), 'Switch V2  ×  Windows 11 ARM64', font=F(44, True), fill=C['cyan'])
        d.text((1280, 300), 'PROJECT', font=F(68, True), fill=(36, 46, 62))
        d.text((1280, 382), 'AUTHOR', font=F(68, True), fill=(36, 46, 62))
        for r in (150, 200, 250):
            d.arc([1350 - r, 650 - r, 1350 + r, 650 + r], 200, 340, fill=(245, 158, 11, 70), width=4)
        d.text((1350, 650), '秋实chasE', font=F(34, True), fill=C['amber'], anchor='mm')
    im = draw(im, f)
    im = card(im, 100, 640, 1100, 180, '项目发起 · 实现 · 整合 · 测试', ['ACPI / DSDT 修补 · 风扇冲突修复 · NVK/tgd3d 构建链 · 最终启动与驱动包整合'], C['amber'], title_size=32, body_size=25)
    im = card(im, 100, 850, 1100, 90, '感谢所有上游开源项目与贡献者', None, C['dim'], title_size=24, fill=(8, 14, 26))
    im.save(os.path.join(SLIDES, 'author.png'))

'''
s=s.replace("# build all\ns_cold_open();", author_fn + "# build all\ns_cold_open();", 1)
s=s.replace("s_contrib(); s_thanks_upstream(); s_thanks_tools(); s_disclaimer(); s_roadmap(); s_end()", "s_contrib(); s_thanks_upstream(); s_thanks_tools(); s_author(); s_roadmap(); s_end()")
open(p2,'w',encoding='utf-8').write(s)
print('slides patched')
