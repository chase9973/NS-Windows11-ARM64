import struct
p=r'C:\b\bsod\121426-57203-01.dmp'
d=open(p,'rb').read(0x200)
print('len',len(d))
for i in range(0,0x100,16):
    row=d[i:i+16]
    print('%04x'%i, row.hex(' '), ''.join(chr(c) if 32<=c<127 else '.' for c in row))
# candidate bugcheck at 0x38 (u32) and params at 0x40 etc
code=struct.unpack_from('<I',d,0x38)[0]
print('u32@0x38',hex(code))
for off in (0x3c,0x40,0x48,0x50,0x58):
    print(hex(off), hex(struct.unpack_from('<Q',d,off)[0]))
