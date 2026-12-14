import re, struct
p=r'C:\b\bsod\121426-57203-01.dmp'
d=open(p,'rb').read()
names=[b.decode('utf-16le','ignore') for b in re.findall(rb'(?:[\x20-\x7e]\x00){4,}', d) if b'.sys' in b.lower().decode('utf-16le','ignore')]
for target in ['WdBoot.sys','switchfan','switchjoycon','tegragpurender','tegra210gpio','Wdf01000.sys']:
    b=target.encode('utf-16le')
    offs=[m.start() for m in re.finditer(re.escape(b), d)]
    print('===',target,offs[:5])
    for off in offs[:2]:
        s=max(0,off-80); e=min(len(d),off+160)
        chunk=d[s:e]
        # print qwords before name
        for i in range(0, min(80,len(chunk)), 16):
            row=chunk[i:i+16]
            print('%08x'%(s+i), row.hex(' '), ''.join(chr(c) if 32<=c<127 else '.' for c in row))
        print('---')
# count and show all names order with offsets
alln=[]
for m in re.finditer(rb'(?:[\x20-\x7e]\x00){4,}', d):
    try: t=m.group().decode('utf-16le','ignore')
    except: continue
    if '.sys' in t.lower(): alln.append((m.start(),t))
print('total names',len(alln))
for off,t in alln:
    if any(k in t.lower() for k in ['switch','tegra','gpio','i2c','fan','joy','wdf','dxgkrnl','ntoskrnl','hal','acpi']):
        print(hex(off), t)
