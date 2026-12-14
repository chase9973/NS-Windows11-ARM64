import struct, glob, os
shim_path = r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\build\shim-nouhs.text'
out_dir = r'C:\b\out'
shim_base = bytearray(open(shim_path, 'rb').read())
assert bytes(shim_base[8:16]) == b'WPSHIM01', shim_base[8:16]
while len(shim_base) % 8:
    shim_base.append(0)
for fd in sorted(glob.glob(os.path.join(out_dir, 'fd-*.fd'))):
    name = os.path.splitext(os.path.basename(fd))[0].replace('fd-', '')
    data = open(fd, 'rb').read()
    shim = bytearray(shim_base)
    struct.pack_into('<Q', shim, 0x18, len(data))
    out = os.path.join(out_dir, 'bl33-%s.bin' % name)
    open(out, 'wb').write(bytes(shim) + data)
    print(name, 'fd', len(data), 'shim', len(shim_base), 'total', len(shim) + len(data), 'out', out)
