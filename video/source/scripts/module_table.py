import re, struct
p=r'C:\b\bsod\121426-57203-01.dmp'
d=open(p,'rb').read()
alln=[]
for m in re.finditer(rb'(?:[\x20-\x7e]\x00){4,}', d):
    try: t=m.group().decode('utf-16le','ignore')
    except: continue
    if t.lower().endswith('.sys'): alln.append((m.start(),t))
alln.sort()
print('first names:', [(hex(o),t) for o,t in alln[:6]])
print('last names:', [(hex(o),t) for o,t in alln[-6:]])
# hexdump before first name table region
start=alln[0][0]-0x80
for i in range(start, start+0x100, 16):
    row=d[i:i+16]
    print('%08x'%i, row.hex(' '), ''.join(chr(c) if 32<=c<127 else '.' for c in row))
print('=== around 0x14000-0x14d00 sample ===')
for i in range(0x14000, 0x14400, 16):
    row=d[i:i+16]
    print('%08x'%i, row.hex(' '), ''.join(chr(c) if 32<=c<127 else '.' for c in row))
# find qwords in kernel module style ranges and print counts/locations
import collections
cnt=0
for i in range(0, len(d)-8, 8):
    q=struct.unpack_from('<Q', d, i)[0]
    if 0xfffff80000000000 <= q <= 0xfffff80fffffffff:
        if cnt<20: print('Q', hex(i), hex(q))
        cnt+=1
print('kernel-ish qwords', cnt)
