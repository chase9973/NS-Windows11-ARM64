p="/c/b/NintendoSwitchPkg/AcpiTables/Dsdt/Dsdt.asl"
s=open(p).read()
old='Name (_HID, "PNP0D40")\n            Name (_UID, Zero)'
new='Name (_HID, "NVDA0101")\n            Name (_CID, "NVD0D40")\n            Name (_UID, Zero)\n            Name (_RMV, Zero)'
if old in s:
    s=s.replace(old,new,1)
oldchild='''            Device (SDMM)
            {
                Name (_ADR, Zero)
                Method (_RMV, 0, NotSerialized)
                {
                    Return (Zero)
                }
            }'''
newchild='''            Device (CARD)
            {
                Name (_ADR, Zero)
                Name (_RMV, Zero)
            }'''
if oldchild in s:
    s=s.replace(oldchild,newchild,1)
open(p,"w").write(s)
print("DSDT pagefile override applied", "NVDA0101" in s, "Device (CARD)" in s, "SDMM" in s)
