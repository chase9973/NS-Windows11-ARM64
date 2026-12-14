import json, re, os
BASE=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video'
# ---- narration ----
p=os.path.join(BASE,'scripts','narration.json')
data=json.load(open(p,encoding='utf-8'))
changed=[]
for seg in data['segments']:
    if seg['id']=='hook':
        new=seg['text'].replace('CPU 2.6GHz','CPU 2.4GHz')
    elif seg['id']=='cpu':
        new='CPU 从默认 1.78GHz，验证过 2.4 和 2.6 两档；2.6 在 GPU 同时开启时稳定性不够，最终保留 2.4GHz，实测 2400 兆赫兹。内存保持 1600MHz。'
    elif seg['id']=='cpu_verify':
        new='CPU 2.4GHz 对应 PLLX 0x00007D02、VOUT 0xC8；验证不是看设备管理器一眼，而是三层：KMD 参数、UMD/ICD 注册、DWM 实际合成。最终一个包，Hekate 里只剩一个 Windows 入口。'
    else:
        new=seg['text']
    if new!=seg['text']:
        seg['text']=new; changed.append(seg['id'])
json.dump(data,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('changed narration',changed)
# ---- slides ----
sp=os.path.join(BASE,'scripts','make_slides.py')
s=open(sp,encoding='utf-8').read()
reps=[
 ("'GPU 硬件加速 · 2.6GHz · 风扇 · Joy-Con · 6 分钟看懂整条链路'","'GPU 硬件加速 · 2.4GHz · 风扇 · Joy-Con · 6 分钟看懂整条链路'"),
 ("'完整 WDDM 桌面  ·  GPU 硬件加速  ·  CPU 2.6GHz  ·  风扇可控  ·  Joy-Con 可用'","'完整 WDDM 桌面  ·  GPU 硬件加速  ·  CPU 2.4GHz  ·  风扇可控  ·  Joy-Con 可用'"),
 ("('CPU 2592 MHz', C['red'])","('CPU 2400 MHz', C['red'])"),
 ("'结果三：CPU 2.6GHz', '从 1.78GHz 到 2.6GHz；三个档位都验证过'","'结果三：CPU 2.4GHz', '2.4 / 2.6 两档验证；2.6+GPU 不稳，最终 2.4'"),
 ("'2592', 'MHz  ·  当前频率', C['red'], note='默认 1785 → 2400 → 2592 MHz'","'2400', 'MHz  ·  当前频率', C['red'], note='默认 1785 → 2400；2592 已验证但 GPU 高负载不稳'"),
 ("'1.78GHz  ·  2.4GHz  ·  2.6GHz'","'1.78GHz  ·  2.4GHz  ·  2.6GHz（已验证）'"),
 ("'PLLX  0x00008702   ·   VOUT  0xD2'","'PLLX  0x00007D02   ·   VOUT  0xC8'"),
 ("'注意：2.6GHz 属于超频；散热与稳定性因机器而异'","'注意：2.6GHz + GPU 高负载不稳定；最终保留 2.4GHz'"),
 ("'启动链 → GPU 三层 → 三个卡点 → 2.6GHz 与验证'","'启动链 → GPU 三层 → 三个卡点 → 2.4GHz 与验证'"),
 ("'2.6GHz 与三层验证', '频率只是结果，稳定性靠整条链'","'2.4GHz 与三层验证', '频率只是结果，稳定性靠整条链'"),
 ("'2592 MHz', 'CPU 当前频率', C['red'], note='PLLX 0x00008702 · VOUT 0xD2'","'2400 MHz', 'CPU 当前频率', C['red'], note='PLLX 0x00007D02 · VOUT 0xC8'"),
 ("'最终一个包：2.6GHz + GPU + 风扇 + Joy-Con；Hekate 里只剩一个 Windows 入口'","'最终一个包：2.4GHz + GPU + 风扇 + Joy-Con；Hekate 里只剩一个 Windows 入口'"),
 ("('实验性项目', '不保证稳定性与兼容性；2.6GHz 属于超频，散热与体质因机器而异')","('实验性项目', '不保证稳定性与兼容性；2.4GHz 为稳定档，2.6GHz+GPU 高负载不稳定')"),
 ("'更多游戏/外设兼容与长时间稳定性验证；2.4GHz / 2.6GHz 档位建议'","'更多游戏/外设兼容与长时间稳定性验证；2.4GHz 长期稳定性'"),
]
for a,b in reps:
    if a not in s: print('MISS',a[:60])
    s=s.replace(a,b)
open(sp,'w',encoding='utf-8').write(s)
print('slides refs remaining:', [l.strip() for l in s.splitlines() if '2.6' in l and ('26' in l)][:10])
# ---- changed TTS script ----
tts = r'''import sys, os, json, asyncio, subprocess, wave
sys.path.insert(0, r'C:\b\pylibs')
import edge_tts
BASE = r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video'
FF = r'C:\b\iff\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe'
data = json.load(open(os.path.join(BASE, 'scripts', 'narration.json'), encoding='utf-8'))
durs = json.load(open(os.path.join(BASE, 'audio', 'durations.json')))
changed = ['hook', 'cpu', 'cpu_verify']
voice = data['voice']; rate = data['rate']
async def synth(seg):
    mp3 = os.path.join(BASE, 'audio', seg['id'] + '.mp3')
    wav = os.path.join(BASE, 'audio', seg['id'] + '.wav')
    c = edge_tts.Communicate(seg['text'], voice, rate=rate)
    await c.save(mp3)
    subprocess.run([FF, '-hide_banner', '-loglevel', 'error', '-y', '-i', mp3, '-ar', '48000', '-ac', '2', wav], check=True)
    with wave.open(wav, 'rb') as w:
        return w.getnframes() / w.getframerate()
async def main():
    for seg in data['segments']:
        if seg['id'] in changed:
            d = await synth(seg); durs[seg['id']] = d; print('changed', seg['id'], round(d, 2), flush=True)
    json.dump(durs, open(os.path.join(BASE, 'audio', 'durations.json'), 'w'), indent=2)
    print('TOTAL_AUDIO', round(sum(durs.values()), 2))
asyncio.run(main())
'''
open(os.path.join(BASE,'scripts','gen_tts_changed.py'),'w',encoding='utf-8').write(tts)
print('written gen_tts_changed')
