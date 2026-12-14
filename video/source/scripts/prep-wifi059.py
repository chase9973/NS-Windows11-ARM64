import os, re
wifi=r'C:\b\wifi-build'
old=open(r'B:\agent\wifi\switchwifi.inf',encoding='utf-8',errors='replace').read()
new=re.sub(r'DriverVer=[^,\r\n]+,[0-9.]+', 'DriverVer=05/02/2022,0.5.9.0', old, count=1)
new=new.replace('; drivers/SwitchWifi/package/switchwifi.inf, GPL-2.0); only the strings are changed, and DriverVer', '; drivers/SwitchWifi/package/switchwifi.inf, GPL-2.0); 0.5.9.0 build, DriverVer')
open(os.path.join(wifi,'switchwifi-059.inf'),'w',encoding='utf-8').write(new)
print('inf version:', re.search(r'DriverVer=.*', new).group(0))
print('sys:', os.path.getsize(os.path.join(wifi,'pkg','switchwifi.sys')))
