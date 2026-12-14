import os, math, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

W, H = 1920, 1080
BASE = r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video'
SLIDES = os.path.join(BASE, 'slides')
ASSETS = os.path.join(BASE, 'assets')
os.makedirs(SLIDES, exist_ok=True)
FONT_B = r'C:\Windows\Fonts\msyhbd.ttc'
FONT_R = r'C:\Windows\Fonts\msyh.ttc'
FONT_M = r'C:\Windows\Fonts\consola.ttf'
FONT_MB = r'C:\Windows\Fonts\consolab.ttf'
C = {
    'bg': (6, 10, 20), 'panel': (12, 22, 38), 'panel2': (16, 28, 48),
    'text': (236, 242, 250), 'muted': (150, 166, 188), 'dim': (100, 118, 145),
    'red': (255, 59, 92), 'cyan': (45, 226, 230), 'blue': (59, 130, 246),
    'green': (34, 197, 94), 'amber': (245, 158, 11), 'purple': (168, 85, 247),
    'white': (255, 255, 255),
}
_fc = {}
def F(size, bold=False, mono=False):
    key = (size, bold, mono)
    if key not in _fc:
        path = (FONT_MB if bold else FONT_M) if mono else (FONT_B if bold else FONT_R)
        _fc[key] = ImageFont.truetype(path, size)
    return _fc[key]

def bg(accent='red'):
    arr = np.zeros((H, W, 3), dtype=np.float32)
    top = np.array([5, 9, 18], dtype=np.float32); bot = np.array([9, 16, 28], dtype=np.float32)
    for y in range(H):
        arr[y, :, :] = top + (bot - top) * (y / H)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    def glow(cx, cy, r, col, strength):
        d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
        a = np.clip(1 - d, 0, 1) ** 2 * strength
        for k in range(3):
            arr[:, :, k] += col[k] * a
    glow(1580, 80, 700, (255, 59, 92) if accent == 'red' else (45, 226, 230), 0.22)
    glow(120, 980, 650, (45, 226, 230), 0.12)
    glow(900, 300, 900, (59, 130, 246), 0.07)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGB')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for x in range(0, W, 96):
        d.line([(x, 0), (x, H)], fill=(120, 160, 220, 10), width=1)
    for y in range(0, H, 96):
        d.line([(0, y), (W, y)], fill=(120, 160, 220, 10), width=1)
    # circuit traces
    trac = (90, 140, 190, 26)
    traces = [
        [(0, 760), (220, 760), (280, 700), (460, 700), (520, 760), (760, 760)],
        [(0, 860), (140, 860), (200, 920), (380, 920), (440, 860), (640, 860)],
        [(1320, 1010), (1320, 940), (1420, 840), (1620, 840), (1680, 780), (1920, 780)],
        [(1500, 0), (1500, 70), (1600, 170), (1600, 260)],
        [(1180, 0), (1180, 90), (1100, 170), (1100, 260)],
    ]
    for t in traces:
        d.line(t, fill=trac, width=2)
        for p in (t[0], t[-1]):
            d.ellipse([p[0]-4, p[1]-4, p[0]+4, p[1]+4], fill=(90, 140, 190, 60))
    img = Image.alpha_composite(img.convert('RGBA'), ov).convert('RGB')
    return img

def draw(im, fn):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); fn(d); return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')

def header(im, section, compact=False):
    def f(d):
        d.rectangle([96, 46, 106, 76], fill=C['red'])
        d.text((122, 48), 'SWITCH V2  ×  WINDOWS 11 ARM64', font=F(22, True), fill=C['muted'])
        tabs = [('01 实际成果', 1), ('02 理论实现', 2), ('03 贡献与感谢', 3)]
        x = 600 if compact else 1136
        for label, sec in tabs:
            w = 210
            active = sec == section
            if active:
                d.rounded_rectangle([x, 36, x + w, 80], radius=22, fill=C['red'] if section == 1 else (C['cyan'] if section == 2 else C['amber']))
                d.text((x + 22, 45), label, font=F(22, True), fill=(8, 12, 22))
            else:
                d.rounded_rectangle([x, 36, x + w, 80], radius=22, outline=(70, 88, 112), width=2)
                d.text((x + 22, 45), label, font=F(22), fill=C['dim'])
            x += w + 14
    return draw(im, f)

def footer(im, page, total=23):
    def f(d):
        d.line([(96, 1006), (1824, 1006)], fill=(60, 76, 98, 180), width=1)
        d.text((96, 1020), 'EXPERIMENTAL  ·  非官方项目', font=F(18), fill=C['dim'])
        d.text((1760, 1020), f'{page:02d} / {total:02d}', font=F(18, mono=True), fill=C['dim'])
    return draw(im, f)

def wrap(text, font, maxw):
    lines = []
    for para in text.split('\n'):
        cur = ''
        for ch in para:
            if font.getlength(cur + ch) <= maxw or not cur:
                cur += ch
            else:
                lines.append(cur); cur = ch
        lines.append(cur)
    return lines

def txt(d, x, y, text, font, fill=C['text'], maxw=None, lh=None):
    if maxw is None:
        d.text((x, y), text, font=font, fill=fill); return y + font.size
    lh = lh or int(font.size * 1.42)
    for line in wrap(text, font, maxw):
        d.text((x, y), line, font=font, fill=fill); y += lh
    return y

def card(im, x, y, w, h, title, lines=None, color=C['cyan'], title_size=32, body_size=24, fill=C['panel'], alpha=238, mono=False, tag=None):
    def f(d):
        d.rounded_rectangle([x, y, x + w, y + h], radius=18, fill=fill + (alpha,), outline=color + (160,), width=2)
        d.rounded_rectangle([x, y + 18, x + 6, y + h - 18], radius=3, fill=color + (255,))
        ty = y + 22
        if tag:
            tw = F(18, True).getlength(tag) + 24
            d.rounded_rectangle([x + 28, ty, x + 28 + tw, ty + 30], radius=15, fill=color + (55,), outline=color + (150,), width=1)
            d.text((x + 40, ty + 4), tag, font=F(18, True), fill=color)
            ty += 42
        d.text((x + 28, ty), title, font=F(title_size, True, mono=False), fill=C['text'])
        ty += title_size + 16
        if lines:
            for line in lines:
                if isinstance(line, tuple):
                    t, col = line
                else:
                    t, col = line, C['muted']
                ff = F(body_size, mono=mono)
                ty = txt(d, x + 28, ty, t, ff, col, maxw=w - 56, lh=int(body_size * 1.45)) + 6
    return draw(im, f)

def stat(im, x, y, w, h, value, label, color=C['cyan'], note=None):
    def f(d):
        d.rounded_rectangle([x, y, x + w, y + h], radius=18, fill=C['panel2'] + (230,), outline=color + (140,), width=2)
        d.text((x + 28, y + 18), value, font=F(58, True), fill=color)
        d.text((x + 28, y + 92), label, font=F(24, True), fill=C['text'])
        if note:
            d.text((x + 28, y + 128), note, font=F(20), fill=C['muted'])
    return draw(im, f)

def chip(im, x, y, text, color=C['cyan'], size=24, solid=False, fill=None):
    w = F(size, True).getlength(text) + 40
    def f(d):
        if solid:
            d.rounded_rectangle([x, y, x + w, y + size + 22], radius=(size + 22) // 2, fill=color + (255,))
            d.text((x + 20, y + 7), text, font=F(size, True), fill=(8, 12, 22))
        else:
            d.rounded_rectangle([x, y, x + w, y + size + 22], radius=(size + 22) // 2, fill=(fill or C['panel']) + (220,), outline=color + (170,), width=2)
            d.text((x + 20, y + 7), text, font=F(size, True), fill=color)
    return draw(im, f), w

def title(im, text, sub=None, color=C['text'], y=136, size=72, maxw=1180, badge=None):
    def f(d):
        # accent mark
        d.rounded_rectangle([96, y + 12, 106, y + size + 4], radius=4, fill=C['red'] if color != C['amber'] else C['amber'])
        d.text((126, y), text, font=F(size, True), fill=color)
        yy = y + size + 18
        if sub:
            d.text((128, yy), sub, font=F(28), fill=C['muted'])
            yy += 46
        if badge:
            d.rounded_rectangle([128, 88, 128 + F(22, True).getlength(badge) + 44, 128], radius=20, fill=C['red'] + (40,), outline=C['red'] + (160,), width=1)
            d.text((150, 96), badge, font=F(22, True), fill=C['red'])
    return draw(im, f)

def arrow(d, x1, y1, x2, y2, color, w=4, head=12):
    d.line([(x1, y1), (x2, y2)], fill=color, width=w)
    ang = math.atan2(y2 - y1, x2 - x1)
    a1 = ang + math.pi * 0.82; a2 = ang - math.pi * 0.82
    d.polygon([(x2, y2), (x2 + head * math.cos(a1), y2 + head * math.sin(a1)), (x2 + head * math.cos(a2), y2 + head * math.sin(a2))], fill=color)

def video_slide_base(name, section, page, title_text, sub=None, badge=None, kicker=None):
    im = bg('red' if section == 1 else ('cyan' if section == 2 else 'amber'))
    im = header(im, section, compact=True)
    im = title(im, title_text, sub, y=148, size=66, badge=badge)
    im = footer(im, page)
    # frame placeholder
    def f(d):
        d.rounded_rectangle([1324, 82, 1860, 1000], radius=26, fill=(8, 14, 26, 235), outline=(60, 84, 112, 255), width=2)
        d.rounded_rectangle([1338, 96, 1846, 986], radius=18, fill=(2, 4, 8, 255))
        if kicker:
            d.text((1338, 44), kicker, font=F(18), fill=C['dim'])
    im = draw(im, f)
    im.save(os.path.join(SLIDES, name + '.png'))

# ---------- slides ----------
def s_cold_open():
    im = bg('red'); im = header(im, 1, compact=True); im = footer(im, 1)
    def f(d):
        d.text((100, 220), 'Switch V2', font=F(104, True), fill=C['text'])
        d.text((100, 338), '× Windows 11 ARM64', font=F(67, True), fill=C['cyan'])
        d.text((104, 448), '从黑屏，到完整桌面', font=F(54, True), fill=C['text'])
        d.text((106, 532), 'GPU 硬件加速 · 2.4GHz · 风扇 · Joy-Con · 6 分钟看懂整条链路', font=F(28), fill=C['muted'])
        d.rounded_rectangle([104, 610, 1150, 614], radius=2, fill=C['red'])
        d.text((104, 654), '项目作者：秋实chasE  ·  HAC-001-01  ·  Mariko T210B01  ·  Iowa', font=F(22), fill=C['dim'])
        d.rounded_rectangle([1324, 82, 1860, 1000], radius=26, fill=(8, 14, 26, 235), outline=(60, 84, 112, 255), width=2)
        d.rounded_rectangle([1338, 96, 1846, 986], radius=18, fill=(2, 4, 8, 255))
        d.text((1338, 44), '实机画面  ·  LOCAL FOOTAGE', font=F(18), fill=C['dim'])
    im = draw(im, f); im.save(os.path.join(SLIDES, 'cold_open.png'))

def s_title_hook():
    video_slide_base('title_hook', 1, 2, '这是一台 Switch V2', '现在，它跑的是完整版 Windows 11 ARM64', badge='实机画面', kicker='DEMO  ·  实际成果展示')
    im = Image.open(os.path.join(SLIDES, 'title_hook.png'))
    im = card(im, 100, 350, 1100, 160, '不是串流，也不是只能看看设置', ['完整 WDDM 桌面  ·  GPU 硬件加速  ·  CPU 2.4GHz  ·  风扇可控  ·  Joy-Con 可用'], C['cyan'], body_size=27)
    for i, (t, col) in enumerate([('GPU 硬件加速', C['cyan']), ('CPU 2400 MHz', C['red']), ('风扇可控', C['amber']), ('Joy-Con 可用', C['green'])]):
        im = card(im, 100 + i * 282, 550, 262, 150, t, ['已验证'], col, title_size=28, body_size=22)
    im = card(im, 100, 740, 1100, 130, '接下来 6 分钟', ['实际成果展示  →  理论实现  →  项目贡献与感谢名单'], C['blue'], title_size=30, body_size=25)
    im.save(os.path.join(SLIDES, 'title_hook.png'))

def s_gpu_results():
    video_slide_base('gpu_results', 1, 3, '结果一：GPU 桌面硬件加速', '不再是 CPU 软渲染；DWM 走 WDDM 硬件合成', badge='实机画面', kicker='RESULT  ·  GPU')
    im = Image.open(os.path.join(SLIDES, 'gpu_results.png'))
    im = card(im, 100, 340, 540, 210, '显示适配器', ['Tegra X1 (GM20B)', 'KMD 0.1.0.161 · native submit'], C['cyan'], tag='DEVICE')
    im = card(im, 660, 340, 540, 210, '用户态链路', ['tgd3d UMD  (D3D10 → Vulkan)', 'NVK Vulkan ICD  (libvulkan_nouveau)'], C['red'], tag='UMD / ICD')
    im = card(im, 100, 580, 1100, 145, '可以看到的证据', ['任务管理器 GPU 占用  ·  设备管理器无感叹号  ·  DWM 硬件合成'], C['green'], title_size=28, body_size=24)
    im = stat(im, 100, 755, 350, 160, '0x13A', 'HardwareStage', C['cyan'])
    im = stat(im, 472, 755, 350, 160, '0', 'PanelStatus', C['green'])
    im = stat(im, 844, 755, 356, 160, '729.6MHz', 'GPU 频率 / 800mV', C['red'])
    im.save(os.path.join(SLIDES, 'gpu_results.png'))

def s_sys_results():
    video_slide_base('sys_results', 1, 4, '结果二：完整桌面体验', '蓝桌面 · 设置 · 任务管理器 · 网络与音频', badge='实机画面', kicker='RESULT  ·  DESKTOP')
    im = Image.open(os.path.join(SLIDES, 'sys_results.png'))
    im = card(im, 100, 350, 340, 250, 'WiFi', ['BCM4356', '5GHz 已连接', '585 / 702 Mbps'], C['cyan'], tag='NET')
    im = card(im, 470, 350, 340, 250, '蓝牙 / 音频', ['Bluetooth UART', 'Switch Audio', '可正常输出'], C['purple'], tag='I/O')
    im = card(im, 840, 350, 360, 250, '桌面合成', ['DWM 硬件路径', '设置 / 任务管理器', '窗口正常绘制'], C['green'], tag='WDDM')
    im = card(im, 100, 640, 1100, 150, '一个包，不只是能亮屏', ['WiFi、蓝牙、音频、显示、输入都在这一个 Windows 11 ARM64 里'], C['blue'], title_size=28, body_size=25)
    im = card(im, 100, 820, 1100, 90, '说明：WiFi 测速为 5GHz 环境实测；不同路由器会有差异', None, C['dim'], title_size=21, fill=(8, 14, 26))
    im.save(os.path.join(SLIDES, 'sys_results.png'))

def s_cpu_results():
    video_slide_base('cpu_results', 1, 5, '结果三：CPU 2.4GHz', '2.4 / 2.6 两档验证；2.6+GPU 不稳，最终 2.4', badge='实机画面', kicker='RESULT  ·  CPU')
    im = Image.open(os.path.join(SLIDES, 'cpu_results.png'))
    im = stat(im, 100, 350, 480, 240, '2400', 'MHz  ·  当前频率', C['red'], note='默认 1785 → 2400；2592 已验证')
    im = card(im, 620, 350, 580, 110, '三档都验证过', ['1.78GHz  ·  2.4GHz  ·  2.6GHz（已验证）'], C['cyan'], title_size=27, body_size=24)
    im = card(im, 620, 480, 580, 110, '内存保持默认', ['1600MHz  ·  LPDDR4X-3200  ·  未超频'], C['blue'], title_size=27, body_size=24)
    im = card(im, 100, 650, 1100, 140, '频率对应参数', ['PLLX  0x00007D02   ·   VOUT  0xC8'], C['amber'], title_size=28, body_size=26, mono=True)
    im = card(im, 100, 820, 1100, 90, '注意：2.6GHz + GPU 高负载不稳定；最终保留 2.4GHz', None, C['dim'], title_size=22, fill=(8, 14, 26))
    im.save(os.path.join(SLIDES, 'cpu_results.png'))

def s_fan_results():
    im = bg('red'); im = header(im, 1); im = footer(im, 6)
    im = title(im, '结果四：风扇可控', '从 0x1F 黄色感叹号，到正常启动', badge='驱动状态 · 实测日志')
    im = card(im, 100, 330, 560, 200, '驱动状态', ['switchfan 1.0.0.39', 'SymbolicLinkStatus = 0'], C['cyan'], tag='KMD SERVICE', body_size=27)
    im = card(im, 690, 330, 560, 200, '背光 / PWM', ['BacklightAvailable = 1', 'Brightness = 0xff'], C['amber'], tag='PWM0', body_size=27)
    im = card(im, 100, 565, 560, 200, '名称冲突修复', ['设备名 SwitchFanCtl', '避开 swbatt 的 SwitchBacklight'], C['green'], tag='FIX', body_size=26)
    im = card(im, 690, 565, 560, 200, '控制方式', ['手动调速可以拉动', '温度传感器数据仍在完善'], C['red'], tag='UI', body_size=26)
    im = card(im, 100, 800, 1150, 120, '不再黄色感叹号', ['安装脚本自动重启设备；v1.0.0.39 强制替换掉同版本旧驱动'], C['blue'], title_size=28, body_size=24)
    # decorative fan rings
    def f(d):
        for r in (90, 130, 170, 210):
            d.arc([1470 - r, 320 - r, 1470 + r, 320 + r], 20, 300, fill=(45, 226, 230, 50), width=3)
        d.text((1360, 560), 'PWM 0x7000A000', font=F(24, mono=True), fill=C['dim'])
        d.text((1360, 600), 'TMP451 @ I2C1 0x4C', font=F(24, mono=True), fill=C['dim'])
        d.text((1360, 640), '（温度读取待完善）', font=F(22), fill=C['dim'])
    im = draw(im, f)
    im.save(os.path.join(SLIDES, 'fan_results.png'))

def s_joycon_results():
    im = bg('red'); im = header(im, 1); im = footer(im, 7)
    im = title(im, '结果五：Joy-Con 插上即用', '不配对蓝牙，导轨直连；VHF HID 正常创建', badge='驱动状态 · 实测日志')
    im = card(im, 100, 330, 560, 190, 'ACPI 枚举', ['SWOA0910 · 无 _DEP', 'Switch Detachable Rail Gamepad'], C['cyan'], tag='ACPI', body_size=25)
    im = card(im, 690, 330, 560, 190, '主板 ID', ['JPWR(2) → 0x4A430002', 'Iowa (HAC-001-01)'], C['amber'], tag='BOARD ID', body_size=26)
    im = card(im, 100, 550, 560, 190, 'GPIO 资源', ['GPI0 8 个独立中断', 'detect / charge 引脚可用'], C['green'], tag='GPI0', body_size=26)
    im = card(im, 690, 550, 560, 190, 'HID 输出', ['VHF 子设备创建成功', 'HID_DEVICE_SYSTEM_VHF'], C['purple'], tag='VHF', body_size=26)
    im = card(im, 100, 775, 1150, 140, 'joy.cpl 可识别，按键/摇杆有输入', ['左右 Joy-Con 插上导轨即可使用；Pro 手柄/蓝牙配对不在本驱动范围'], C['blue'], title_size=30, body_size=24)
    im.save(os.path.join(SLIDES, 'joycon_results.png'))

def s_before():
    im = bg('red'); im = header(im, 1); im = footer(im, 8)
    im = title(im, '几小时前，它还是三块砖', '同一台机器、同一张卡：设备管理器实拍', badge='BEFORE  ·  调试过程')
    items = [
        ('before1_crop.jpg', '风扇 / GPI0 / I2C', '全是黄色感叹号', '0x1F  ·  0xC0000035', C['red']),
        ('before2_crop.jpg', 'Joy-Con', '黄色感叹号 + 未知设备', '驱动未能启动', C['amber']),
        ('before3_crop.jpg', 'ACPI JPWR', '返回 0，驱动拒绝启动', 'Board ID 校验失败', C['purple']),
    ]
    for i, (fn, t1, t2, err, col) in enumerate(items):
        x = 96 + i * 588
        def f(d):
            d.rounded_rectangle([x, 300, x + 548, 860], radius=18, fill=C['panel'] + (238,), outline=col + (150,), width=2)
            d.rounded_rectangle([x, 300, x + 548, 310], radius=4, fill=col + (255,))
        im = draw(im, f)
        img = Image.open(os.path.join(ASSETS, 'shots', fn)).convert('RGB')
        maxw, maxh = 500, 360
        sc = min(maxw / img.width, maxh / img.height)
        img = img.resize((int(img.width * sc), int(img.height * sc)), Image.LANCZOS)
        im.paste(img, (x + (548 - img.width) // 2, 326 + (360 - img.height) // 2))
        def g(d):
            d.text((x + 24, 706), t1, font=F(27, True), fill=C['text'])
            d.text((x + 24, 746), t2, font=F(23), fill=col)
            d.text((x + 24, 790), err, font=F(22), fill=C['dim'])
        im = draw(im, g)
    im = card(im, 96, 880, 1728, 72, '结果：一个能进桌面，但不能用 GPU / 风扇 / 手柄的“半成品”', None, C['dim'], title_size=24, fill=(8, 14, 26))
    im.save(os.path.join(SLIDES, 'before.png'))

def s_section1_outro():
    im = bg('red'); im = header(im, 1); im = footer(im, 9)
    im = title(im, '不是某一个驱动，而是一条链', '结果看完了，下面拆开原理', badge='NEXT  ·  理论实现')
    im = card(im, 100, 330, 360, 220, '启动链', ['Hekate → BL31', '→ shim → UEFI', '→ Windows'], C['cyan'], tag='BOOT')
    im = card(im, 490, 330, 360, 220, 'GPU 三层', ['DWM → tgd3d', '→ NVK → KMD', '→ GM20B'], C['red'], tag='GRAPHICS')
    im = card(im, 880, 330, 360, 220, 'ACPI / 驱动', ['GPI0 八中断', 'JPWR 主板 ID', '设备名冲突'], C['amber'], tag='BLOCKERS')
    im = card(im, 100, 590, 1150, 140, '四个卡点，一条链', ['少接一层，DWM 就黑屏；少修一个，设备就感叹号'], C['blue'], title_size=30, body_size=26)
    im = card(im, 100, 770, 1150, 130, '02  理论实现', ['启动链 → GPU 三层 → 三个卡点 → 2.4GHz 与验证'], C['cyan'], title_size=34, body_size=25)
    im.save(os.path.join(SLIDES, 'section1_outro.png'))

def s_boot_chain():
    im = bg('cyan'); im = header(im, 2); im = footer(im, 10)
    im = title(im, '启动链：从 Hekate 到 Windows', 'UEFI 里的 ACPI 补齐，是后面所有驱动的基础', badge='THEORY  ·  01')
    boxes = [('Hekate', 'L4T 引导'), ('BL31', 'ARM Trusted FW'), ('shim', 'payload 包装'), ('UEFI', 'TEGRA210_EFI'), ('Windows', 'Boot Manager')]
    for i, (t, s) in enumerate(boxes):
        x = 96 + i * 352
        im = card(im, x, 330, 300, 126, t, [s], [C['cyan'], C['blue'], C['purple'], C['amber'], C['green']][i], title_size=32, body_size=21)
        if i < 4:
            def f(d): arrow(d, x + 304, 393, x + 344, 393, C['dim'], w=3, head=10)
            im = draw(im, f)
    im = card(im, 96, 520, 1728, 350, 'DSDT 新增 5 个 ACPI 设备', None, C['cyan'], tag='ACPI', title_size=32)
    devs = [('GPU0', 'SWOA0F01', '显示 / GPU'), ('FAN0', 'SWOA0401', 'PWM0 + TMP451'), ('I2C1', 'SWOA0201', '传感器总线'), ('GPI0', 'SWOA0101', '8 个 IRQ'), ('JYC0', 'SWOA0910', 'Joy-Con 导轨')]
    for i, (n, hid, desc) in enumerate(devs):
        x = 124 + i * 334
        im = card(im, x, 600, 308, 150, n, [hid, desc], C['cyan'] if i != 4 else C['green'], title_size=30, body_size=21, mono=False, tag=None)
    im = card(im, 96, 900, 1728, 70, '先有设备，才有驱动；先有 ACPI 资源，驱动才能 Start', None, C['dim'], title_size=24, fill=(8, 14, 26))
    im.save(os.path.join(SLIDES, 'boot_chain.png'))

def s_why_black():
    im = bg('cyan'); im = header(im, 2); im = footer(im, 11)
    im = title(im, '为什么只有 KMD 会黑屏', 'DWM 强制走 WDDM 硬件路径；不是显卡没点亮，是用户态没接上', badge='THEORY  ·  02')
    im = card(im, 96, 330, 520, 150, 'DWM', ['桌面窗口管理器', 'WDDM 硬件合成路径'], C['cyan'], tag='DESKTOP COMPOSITOR', title_size=32, body_size=23)
    def f(d): arrow(d, 620, 405, 700, 405, C['dim'], w=4)
    im = draw(im, f)
    im = card(im, 704, 330, 470, 150, 'WDDM', ['KMD 显示驱动', '负责面板与扫描输出'], C['blue'], tag='KERNEL MODE', title_size=32, body_size=23)
    im = card(im, 96, 560, 690, 270, '只有 KMD 0.1.0.105', ['没有 D3D 用户态驱动', 'DWM 无法完成硬件合成', '→ 面板有信号，但桌面黑屏'], C['red'], tag='DISPLAY-ONLY', title_size=30, body_size=26)
    im = card(im, 830, 560, 690, 270, '完整栈：KMD .161 + tgd3d + NVK', ['DWM → tgd3d UMD → NVK → KMD', 'DWM 硬件合成成功', '→ 桌面点亮，GPU 有占用'], C['green'], tag='FULL STACK', title_size=29, body_size=26)
    im = card(im, 96, 880, 1728, 80, '关键结论：黑屏不缺“显示驱动”，缺的是 DWM 能调用的 D3D 用户态链路', None, C['amber'], title_size=25, fill=(8, 14, 26))
    im.save(os.path.join(SLIDES, 'why_black.png'))

def s_gpu_stack():
    im = bg('cyan'); im = header(im, 2); im = footer(im, 12)
    im = title(im, '完整 GPU 链路：三层接力', 'DWM → tgd3d → NVK → KMD → GM20B；每一层都不是可选项', badge='THEORY  ·  03')
    chain = [
        ('DWM', '桌面合成', C['cyan']),
        ('tgd3d UMD', 'D3D10 → Vulkan', C['red']),
        ('NVK', '开源 Vulkan 驱动', C['purple']),
        ('KMD .161', 'native submit', C['amber']),
        ('GM20B', 'Tegra X1 GPU', C['green']),
    ]
    for i, (t, s, col) in enumerate(chain):
        x = 96 + i * 352
        im = card(im, x, 340, 300, 150, t, [s], col, title_size=32, body_size=23)
        if i < 4:
            def f(d): arrow(d, x + 304, 415, x + 344, 415, C['dim'], w=3, head=10)
            im = draw(im, f)
    im = card(im, 96, 560, 840, 280, 'KMD 状态（实测）', ['HardwareStage = 0x13A', 'PanelStatus = 0  ·  GPU 729.6MHz / 800mV', 'StartGateStatus = 0', 'BootPermitStatus = 0'], C['cyan'], tag='KMD', body_size=25, mono=False)
    im = card(im, 980, 560, 844, 280, '为什么不能省', ['只有 KMD：DWM 无 UMD，黑屏', '缺 NVK：tgd3d 没有 Vulkan 后端', '缺 native submit：NVK 无法原生提交', '缺 UMD/ICD 注册：DWM 找不到用户态'], C['red'], tag='WHY', body_size=24)
    im = card(im, 96, 880, 1728, 76, '验证顺序：先看 KMD 状态，再看 UMD/ICD 注册，最后看 DWM 实际合成', None, C['dim'], title_size=24, fill=(8, 14, 26))
    im.save(os.path.join(SLIDES, 'gpu_stack.png'))

def s_permit():
    im = bg('cyan'); im = header(im, 2); im = footer(im, 13)
    im = title(im, 'native submit 与激活许可', 'KMD 允许原生提交，DWM 才能把整条链路跑通', badge='THEORY  ·  04')
    im = card(im, 96, 330, 560, 260, '启动许可（二选一）', ['AllowNativeBoot 子键：持久授权', 'TgGpuBootTest161.bin：', '4096 字节，首 DWORD = 1', '一次性消费；或 AllowDesktopStart'], C['amber'], tag='PERMIT', body_size=25)
    im = card(im, 690, 330, 560, 260, 'UMD 注册', ['显示类键 UserModeDriverName 四槽', 'stub / TegraGpuD3DVk', 'TegraGpuD3DVk / stub', 'DWM 用中间两槽加载 UMD'], C['red'], tag='D3D UMD', body_size=25)
    im = card(im, 1284, 330, 540, 260, 'ICD 注册', ['VulkanDriverName →', 'nvk_windows_icd.json', 'library_path →', 'libvulkan_nouveau.dll'], C['purple'], tag='VULKAN ICD', body_size=25)
    im = card(im, 96, 630, 1728, 150, '两层都要对', ['KMD 放行 native submit；显示类键里 UMD/ICD 路径正确；DWM 才会真正走 GPU 硬件合成'], C['cyan'], title_size=30, body_size=26)
    im = card(im, 96, 810, 1728, 120, '小细节：TgGpuBootTest161.bin 必须刚好 4096 字节，首 DWORD 为 1；消费后会写回 0', None, C['dim'], title_size=23, fill=(8, 14, 26))
    im.save(os.path.join(SLIDES, 'permit.png'))

def s_gpio_fix():
    im = bg('cyan'); im = header(im, 2); im = footer(im, 14)
    im = title(im, '卡点 1：GPIO 的 8 个中断', 'WinX 的 JoyCon 分支要求每个 GPIO bank 一个独立 Interrupt', badge='BLOCKER  ·  01')
    im = card(im, 96, 330, 830, 300, '错误写法：1 个 Interrupt，数组塞 8 个向量', ['Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive)', '{ 0x40, 0x41, 0x42, 0x43, 0x57, 0x77, 0x79, 0x9D }', '→ 驱动当作 1 个中断资源'], C['red'], tag='WRONG', body_size=24)
    im = card(im, 960, 330, 864, 300, '正确写法：8 个独立 Interrupt 描述符', ['Interrupt { 0x40 }', 'Interrupt { 0x41 }', '...', 'Interrupt { 0x9D }', '→ 8 个 GPIO bank 各自独立'], C['green'], tag='RIGHT', body_size=24)
    im = card(im, 96, 670, 1728, 150, '连锁反应', ['tegra210gpio Add / Start 失败  →  Joy-Con 拿不到 GpioIo 资源  →  驱动启动失败  →  黄色感叹号 + 未知设备'], C['amber'], title_size=28, body_size=25)
    im = card(im, 96, 850, 1728, 80, '修复：把 GPI0 _CRS 里的中断数组拆成 8 个独立 Interrupt 描述符', None, C['green'], title_size=25, fill=(8, 14, 26))
    im.save(os.path.join(SLIDES, 'gpio_fix.png'))

def s_joycon_fix():
    im = bg('cyan'); im = header(im, 2); im = footer(im, 15)
    im = title(im, '卡点 2：JPWR 返回了 0', 'Joy-Con 驱动启动时校验主板 ID（Iowa = 0x4A430002）', badge='BLOCKER  ·  02')
    code_lines = ['Method (JPWR, 1) {', '  If (Arg0 == 2) {', '#if defined(SWITCH_BOARD_IOWA)', '    Return (0x4A430002)', '#else', '    Return (Zero)', '#endif', '  }', '}']
    im = card(im, 96, 330, 780, 400, 'WinX ASL 原样', code_lines, C['amber'], tag='ASL', title_size=27, body_size=23, mono=True)
    im = card(im, 910, 330, 914, 190, '注入时没有定义 SWITCH_BOARD_IOWA', ['JPWR(2) 返回 0  →  EnterD0 校验失败', '驱动拒绝启动（黄色感叹号）'], C['red'], tag='BEFORE', title_size=28, body_size=25)
    im = card(im, 910, 550, 914, 190, '修复：固定返回 0x4A430002', ['Iowa 主板 ID 通过校验', '驱动进入 D0，创建 VHF HID'], C['green'], tag='AFTER', title_size=28, body_size=25)
    im = card(im, 96, 790, 1728, 140, '另一个隐藏卡点：_DEP', ['JYC0 的 _DEP 引用 GPI0/FAN0，导致 Windows 不枚举设备；去掉后 SWOA0910 才出现，再由 JPWR 决定驱动能否启动'], C['purple'], title_size=28, body_size=24)
    im.save(os.path.join(SLIDES, 'joycon_fix.png'))

def s_fan_fix():
    im = bg('cyan'); im = header(im, 2); im = footer(im, 16)
    im = title(im, '卡点 3：一个设备名引发的血案', 'swbatt 和 switchfan 都创建 \\Device\\SwitchBacklight', badge='BLOCKER  ·  03')
    im = card(im, 96, 330, 520, 150, 'swbatt.sys', ['\\Device\\SwitchBacklight', '电池 / 背光桥'], C['purple'], tag='EXISTING', title_size=30, body_size=23)
    im = card(im, 700, 330, 520, 150, 'switchfan.sys', ['\\Device\\SwitchBacklight', '同一设备名 → 冲突'], C['red'], tag='COLLISION', title_size=30, body_size=23)
    def f(d): arrow(d, 620, 405, 690, 405, C['red'], w=4)
    im = draw(im, f)
    im = card(im, 96, 530, 1728, 130, 'CM_PROB_FAILED_ADD  ·  0x1F  ·  0xC0000035', ['Device has problem 0x1F (FAILED_ADD), problem status 0xC0000035 = 对象名称冲突'], C['red'], title_size=34, body_size=24, mono=False)
    im = card(im, 96, 700, 560, 190, '修复 1：改名', ['SwitchFanCtl', '新设备名 + 新符号链接', 'fanctl 同步打开新设备'], C['green'], tag='RENAME', title_size=28, body_size=24)
    im = card(im, 690, 700, 560, 190, '修复 2：升版本', ['INF DriverVer 1.0.0.38 → 1.0.0.39', '同版本号时 pnputil 不替换旧驱动', '升版本强制更新'], C['amber'], tag='INF', title_size=28, body_size=23)
    im = card(im, 1284, 700, 540, 190, '修复 3：重启设备', ['安装后 pnputil /restart-device', '新驱动立即生效', '风扇手动调速可用'], C['cyan'], tag='RESTART', title_size=28, body_size=23)
    im = card(im, 96, 920, 1728, 50, '旧驱动残留是最容易被忽略的一层：文件已换，DriverStore 里还是旧 sys', None, C['dim'], title_size=22, fill=(8, 14, 26))
    im.save(os.path.join(SLIDES, 'fan_fix.png'))

def s_cpu_verify():
    im = bg('cyan'); im = header(im, 2); im = footer(im, 17)
    im = title(im, '2.4GHz 与三层验证', '频率只是结果，稳定性靠整条链', badge='THEORY  ·  05')
    im = stat(im, 96, 330, 480, 270, '2400 MHz', 'CPU 当前频率', C['red'], note='PLLX 0x00007D02 · VOUT 0xC8')
    im = card(im, 96, 640, 480, 130, '内存', ['1600MHz · LPDDR4X-3200', '未超频'], C['blue'], title_size=28, body_size=24)
    checks = [('KMD 参数', 'InitializeStatus / HardwareStatus / PanelStatus = 0', C['cyan']), ('UMD / ICD 注册', 'UserModeDriverName 四槽 + VulkanDriverName', C['purple']), ('DWM 实际合成', '桌面点亮，任务管理器可见 GPU 占用', C['green'])]
    for i, (t, s, col) in enumerate(checks):
        im = card(im, 620, 330 + i * 150, 1204, 130, t, [s], col, tag='CHECK 0%d' % (i + 1), title_size=28, body_size=24)
    im = card(im, 96, 820, 1728, 120, '最终一个包：2.4GHz + GPU + 风扇 + Joy-Con；Hekate 里只剩一个 Windows 入口', ['从“能开机”到“能日常用”，靠的是每一层都闭环'], C['amber'], title_size=29, body_size=24)
    im.save(os.path.join(SLIDES, 'cpu_verify.png'))

def s_contrib():
    im = bg('amber'); im = header(im, 3); im = footer(im, 18)
    im = title(im, '我们补了什么', '把上游的碎片，拼成一个能用的包', badge='CONTRIBUTION')
    items = [
        ('ACPI / DSDT 修补', ['GPI0 拆成 8 个独立 Interrupt', 'JYC0：_STA 修复、去掉 _DEP', 'JPWR 固定返回 Iowa 0x4A430002'], C['cyan']),
        ('风扇冲突修复', ['SwitchBacklight 名称冲突 → SwitchFanCtl', 'INF 1.0.0.39 强制替换旧驱动', '安装后自动 restart-device'], C['green']),
        ('ARM64 构建链', ['NVK：MSVC 主机 proc-macro + LLVM-MinGW 目标', '预生成 nvkcl、绕过 mesa_clc 依赖', 'tgd3d UMD + KMD .161 构建'], C['red']),
        ('启动 / 安装 / 整合', ['UEFI + Hekate 单入口', 'GPU/Fan/JoyCon 驱动包与安装脚本', '卡上目录清理与最终打包'], C['amber']),
    ]
    for i, (t, lines, col) in enumerate(items):
        x = 96 + (i % 2) * 876; y = 330 + (i // 2) * 280
        im = card(im, x, y, 852, 250, t, lines, col, tag='0%d' % (i + 1), title_size=30, body_size=24)
    im = card(im, 96, 900, 1728, 70, '不是从零造轮子：大部分底层能力来自上游；我们做的是适配、修复和整合', None, C['dim'], title_size=23, fill=(8, 14, 26))
    im.save(os.path.join(SLIDES, 'contrib.png'))

def s_thanks_upstream():
    im = bg('amber'); im = header(im, 3); im = footer(im, 19)
    im = title(im, '站在前人肩膀上', '感谢所有让这件事变可能的人与项目', badge='THANKS  ·  上游项目')
    tiles = [
        ('ruje0504-2 / 滴滴滴耶耶', ['mesa-switch-woa', 'Windows-for-Switch-Drivers', '参考视频与验证基线'], C['red']),
        ('WinX', ['ACPI / Windows 驱动基础', 'SwitchFan / JoyCon', 'SwitchExtensions'], C['cyan']),
        ('Mesa · NVK · nouveau', ['开源图形栈', 'NVK Vulkan 驱动 / nvkmd'], C['purple']),
        ('Hekate · CTCaer', ['L4T 引导', 'bootloader / payload'], C['amber']),
        ('Atmosphere', ['Switch 平台研究', '生态与调试工具'], C['blue']),
        ('Switchroot · Linux Tegra', ['DTS / 内核参考', 'Tegra 平台支持'], C['green']),
        ('EDK2 / UEFI', ['固件基础', 'NintendoSwitchPkg'], C['cyan']),
        ('项目作者 · 秋实chasE', ['项目发起 / 实现 / 整合', 'Switch V2 × Windows 11 ARM64'], C['red']),
    ]
    for i, (t, lines, col) in enumerate(tiles):
        x = 96 + (i % 4) * 438; y = 330 + (i // 4) * 265
        im = card(im, x, y, 414, 235, t, lines, col, title_size=26, body_size=22)
    im = card(im, 96, 900, 1728, 70, '名单按实际使用的项目整理；排名不分先后', None, C['dim'], title_size=23, fill=(8, 14, 26))
    im.save(os.path.join(SLIDES, 'thanks_upstream.png'))

def s_thanks_tools():
    im = bg('amber'); im = header(im, 3); im = footer(im, 20)
    im = title(im, '工具与协作', '没有这些工具，就没有这个包', badge='THANKS  ·  工具与 AI')
    im = card(im, 96, 330, 840, 190, '工具链', ['MSVC / Windows SDK / WDK', 'LLVM-MinGW · Rust (aarch64-pc-windows-gnullvm)', 'Meson · Ninja · Inf2Cat'], C['cyan'], tag='TOOLCHAIN', body_size=25)
    im = card(im, 980, 330, 844, 190, 'AI 协作', ['DeepSeek Harness / DeepSeek', '代码、构建、调试与自动化测试', '秋实chasE 拍板、验证与整合'], C['red'], tag='AI', body_size=25)
    im = card(im, 96, 560, 840, 190, '验证与素材', ['Switch V2 实机测试', '本地实拍素材与调试截图', '多轮启动/驱动状态验证'], C['green'], tag='TESTING', body_size=25)
    im = card(im, 980, 560, 844, 190, '开源社区', ['ruje0504-2 与 WinX 的项目文档', 'Mesa / NVK / nouveau 上游代码', '无数前人的踩坑记录'], C['amber'], tag='COMMUNITY', body_size=25)
    im = card(im, 96, 800, 1728, 100, '还有每一个把开源驱动往前推的人', None, C['dim'], title_size=32, fill=(8, 14, 26))
    im.save(os.path.join(SLIDES, 'thanks_tools.png'))

def s_disclaimer():
    im = bg('amber'); im = header(im, 3); im = footer(im, 21)
    im = title(im, '免责声明', '实验性项目，请先看完再动手', badge='DISCLAIMER')
    rows = [
        ('实验性项目', '不保证稳定性与兼容性；2.4GHz 为稳定档，2.6GHz+GPU 高负载不稳定'),
        ('与厂商无关', '本视频与任天堂、微软、NVIDIA 均无关联；所有商标归各自所有者'),
        ('不提供盗版资源', '不提供游戏、系统镜像或任何盗版内容；请使用合法获取的 Windows 镜像'),
        ('刷机有风险', '修改引导、驱动与 ACPI 可能导致无法开机；请先备份、自担风险'),
        ('验证范围', '当前仅在 Switch V2 / HAC-001-01 / Iowa 主板上验证；Lite / OLED 未验证'),
    ]
    for i, (t, s) in enumerate(rows):
        y = 330 + i * 118
        def f(d, y=y, i=i):
            d.rounded_rectangle([96, y, 1824, y + 98], radius=16, fill=C['panel'] + (235,), outline=(80, 96, 120, 200), width=1)
            d.rounded_rectangle([96, y + 16, 104, y + 82], radius=4, fill=C['amber'])
            d.text((130, y + 16), '0%d' % (i + 1), font=F(22, mono=True), fill=C['dim'])
            d.text((190, y + 14), t, font=F(28, True), fill=C['text'])
            d.text((190, y + 54), s, font=F(23), fill=C['muted'])
        im = draw(im, f)
    im.save(os.path.join(SLIDES, 'disclaimer.png'))

def s_roadmap():
    im = bg('amber'); im = header(im, 3); im = footer(im, 22)
    im = title(im, '接下来', '先把桌面彻底稳住，再往前推进', badge='ROADMAP')
    items = [
        ('01', '开源仓库', '补丁、脚本、构建与安装说明整理；让复现不再靠聊天记录'),
        ('02', '安装教程', '从 Hekate 到 GPU / 风扇 / Joy-Con 驱动的完整步骤'),
        ('03', '温度传感器', 'TMP451 / I2C1 读数完善；自动温控与更细的风扇曲线'),
        ('04', '游戏与兼容', '更多游戏/外设兼容与长时间稳定性验证；2.4GHz 长期稳定性'),
    ]
    for i, (n, t, s) in enumerate(items):
        y = 330 + i * 140
        def f(d, y=y, n=n, t=t, s=s, i=i):
            d.rounded_rectangle([96, y, 1824, y + 118], radius=16, fill=C['panel'] + (235,), outline=(80, 96, 120, 200), width=1)
            d.text((124, y + 26), n, font=F(40, True, mono=True), fill=C['amber'])
            d.text((220, y + 18), t, font=F(30, True), fill=C['text'])
            d.text((220, y + 64), s, font=F(23), fill=C['muted'])
        im = draw(im, f)
    im = card(im, 96, 900, 1728, 70, '欢迎去 GitHub 围观；补丁与文档会逐步整理开放', None, C['dim'], title_size=25, fill=(8, 14, 26))
    im.save(os.path.join(SLIDES, 'roadmap.png'))

def s_end():
    im = bg('amber'); im = header(im, 3); im = footer(im, 23)
    def f(d):
        d.text((960, 290), '感谢观看', font=F(120, True), fill=C['text'], anchor='mm')
        d.text((960, 430), 'Switch V2  ×  Windows 11 ARM64', font=F(42, True), fill=C['cyan'], anchor='mm')
        d.rounded_rectangle([640, 500, 1280, 504], radius=2, fill=C['red'])
        d.text((960, 570), 'GitHub  ·  安装说明见简介', font=F(34), fill=C['muted'], anchor='mm')
        d.rounded_rectangle([760, 640, 1160, 704], radius=32, fill=C['red'])
        d.text((960, 672), '点个 Star  ·  感谢支持', font=F(30, True), fill=(8, 12, 22), anchor='mm')
        d.text((960, 772), '项目作者：秋实chasE', font=F(30, True), fill=C['text'], anchor='mm')
        d.text((960, 820), 'Experimental  ·  非官方项目', font=F(23), fill=C['dim'], anchor='mm')
        d.text((960, 868), 'Standing on the shoulders of open source.', font=F(24, mono=True), fill=C['dim'], anchor='mm')
    im = draw(im, f)
    im.save(os.path.join(SLIDES, 'end.png'))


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

# build all
s_cold_open(); s_title_hook(); s_gpu_results(); s_sys_results(); s_cpu_results(); s_fan_results(); s_joycon_results(); s_before(); s_section1_outro()
s_boot_chain(); s_why_black(); s_gpu_stack(); s_permit(); s_gpio_fix(); s_joycon_fix(); s_fan_fix(); s_cpu_verify()
s_contrib(); s_thanks_upstream(); s_thanks_tools(); s_author(); s_roadmap(); s_end()
print('slides done', len([f for f in os.listdir(SLIDES) if f.endswith('.png')]))
