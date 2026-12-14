p=r'C:\b\bsod\121426-57203-01.dmp'
d=open(p,'rb').read()
for a,b in [(0x14b80,0x14d20),(0x16180,0x162c0),(0x14c00,0x14cec),(0x16200,0x16400)]:
    print('=== %x-%x ==='%(a,b))
    for i in range(a,b,16):
        row=d[i:i+16]
        print('%08x'%i, row.hex(' '), ''.join(chr(c) if 32<=c<127 else '.' for c in row))
