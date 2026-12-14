import sys
sys.path.insert(0, r'C:\b\pylibs')
from minidump.minidumpfile import MinidumpFile
mf = MinidumpFile.parse(r'C:\b\bsod\121426-57203-01.dmp')
print('attrs', [a for a in dir(mf) if not a.startswith('_')])
try:
    print('sysinfo', mf.sysinfo)
except Exception as e: print('sysinfo err', e)
try:
    print('modules count', len(mf.modules.modules))
except Exception as e: print('modules err', e)
arg3 = 0xffff1c6ebd1cf46a
arg1 = 0x0010e39142e30b95
mods = mf.modules.modules if hasattr(mf,'modules') and mf.modules else []
hits=[]
for m in mods:
    base = getattr(m,'baseaddress',0); size = getattr(m,'size',0); name = getattr(m,'name','?')
    if base <= arg3 < base+size: hits.append(('ARG3', name, hex(base), hex(size)))
    if base <= arg1 < base+size: hits.append(('ARG1', name, hex(base), hex(size)))
print('hits', hits)
for m in mods:
    n = (getattr(m,'name','') or '').lower()
    if any(k in n for k in ['switch','tegra','tegragpu','tgd3d','nvk','bcm','bth','audio','swbatt','acpi','ntoskrnl','wdf','usb','wifi','i2c','gpio','fan']):
        print('MOD', hex(getattr(m,'baseaddress',0)), hex(getattr(m,'size',0)), getattr(m,'name',''))
