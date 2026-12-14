import re, struct
p=r'C:\b\bsod\121426-57203-01.dmp'
d=open(p,'rb').read()
name_offs={"CLFS.SYS":0x14cec,"Wdf01000.sys":0x14e3c,"tegragpurender.sys":0x15944,"tegra210gpio.sys":0x15974,"tegra210i2c.sys":0x159bc,"switchfan.sys":0x15ae4,"switchjoycon.sys":0x15b1c,"switchwifi.sys":0x1581c,"switchbt.sys":0x1588c,"switchaudio.sys":0x158ac}
for nm,off in name_offs.items():
    pats=[off.to_bytes(4,'little'), (off+0x2000).to_bytes(4,'little'), (off-0x2000).to_bytes(4,'little')]
    print('===',nm,hex(off))
    for pat in pats:
        hits=[m.start() for m in re.finditer(re.escape(pat), d)]
        if hits:
            print('pat',pat.hex(),'hits',[hex(h) for h in hits[:8]])
            for h in hits[:2]:
                s=max(0,h-48); e=min(len(d),h+80)
                for i in range(s,e,16):
                    row=d[i:i+16]
                    print('%08x'%i, row.hex(' '), ''.join(chr(c) if 32<=c<127 else '.' for c in row))
                print('---')
