import re
p=r'C:\b\bsod\121426-57203-01.dmp'
d=open(p,'rb').read()
# UTF-16LE strings containing .sys
s16 = re.findall(rb'(?:[\x20-\x7e]\x00){4,}', d)
names=[]
for b in s16:
    try: t=b.decode('utf-16le','ignore')
    except: continue
    if '.sys' in t.lower() or 'driver' in t.lower() or 'system32' in t.lower():
        names.append(t)
print('found',len(names))
for n in names[:80]: print(repr(n))
# ascii strings too
a = re.findall(rb'[ -~]{6,}', d)
print('ascii count', len(a))
for b in a:
    t=b.decode('ascii','ignore')
    if any(k in t.lower() for k in ['switch','tegra','tgd3d','nvk','bcm','bth','audio','swbatt','wdf','ntoskrnl','hal.dll','acpi','gpio','i2c']):
        print('A', t[:160])
