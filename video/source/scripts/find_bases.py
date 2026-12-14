import struct, re
p=r'C:\b\bsod\121426-57203-01.dmp'
d=open(p,'rb').read()
arg3=0xffff1c6ebd1cf46a
# find arg3 occurrences
for pat in [struct.pack('<Q',arg3), struct.pack('<Q',0x0010e39142e30b95), struct.pack('<Q',0x0000e39142e30b95)]:
    hits=[m.start() for m in re.finditer(re.escape(pat), d)]
    print('pat',hex(struct.unpack('<Q',pat)[0]),'hits',[hex(h) for h in hits[:10]])
# find qwords in kernel text-ish range and clusters
q=[]
for i in range(0,len(d)-8,8):
    v=struct.unpack_from('<Q',d,i)[0]
    if 0xfffff80000000000 <= v <= 0xfffff80fffffffff:
        q.append((i,v))
print('kernel qwords',len(q))
# clusters by index gaps <=8 bytes (i.e., adjacent qwords)
clusters=[]
cur=[q[0]] if q else []
for item in q[1:]:
    if item[0]-cur[-1][0] <= 8: cur.append(item)
    else: clusters.append(cur); cur=[item]
if cur: clusters.append(cur)
clusters=[c for c in clusters if len(c)>=4]
for c in clusters[:20]:
    print('CL',hex(c[0][0]),'len',len(c),'vals',[hex(x[1]) for x in c[:6]])
# print qwords around arg3 value if present / find structure around 0xffff1c6e in dump via stack
print('arg3 page',hex(arg3 & ~0xfff))
# search for pointers into 0xffff1c6e range
for i in range(0,len(d)-8,8):
    v=struct.unpack_from('<Q',d,i)[0]
    if 0xffff1c6e00000000 <= v <= 0xffff1c6f00000000:
        print('R',hex(i),hex(v))
