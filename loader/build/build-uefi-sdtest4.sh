#!/bin/bash
set -e
export PATH=/usr/bin:/c/msys64/usr/bin:$PATH
B=/c/b
P=/c/Users/Administrator/Documents/deepseek-harness/default-workspace/switch-win/build/danil/patches
E=$B/edk2
N=$B/NintendoSwitchPkg
CPU_MHZ="${CPU_MHZ:-1785}"
CPU_PLLX="${CPU_PLLX:-0x00005D02}"
CPU_VOUT="${CPU_VOUT:-0xAE}"
CLEAN="${CLEAN:-1}"
WIN11="${WIN11:-1}"
TARGET="${TARGET:-RELEASE}"
GPUTEST="${GPUTEST:-0}"
GPUDISPLAY="${GPUDISPLAY:-0}"
echo "CPU_MHZ=$CPU_MHZ CLEAN=$CLEAN WIN11=$WIN11 TARGET=$TARGET GPUTEST=$GPUTEST GPUDISPLAY=$GPUDISPLAY"
mkdir -p "$E/BaseTools/Bin/Win32"
cp "$B/tools/iasl/iasl.exe" "$E/BaseTools/Bin/Win32/" 2>/dev/null || true
if [ -d "$E/BaseTools/Source/C/mw/bin" ]; then cp -f "$E/BaseTools/Source/C/mw/bin/"*.exe "$E/BaseTools/Bin/Win32/"; fi
if [ -f "$E/BaseTools/Source/C/VfrCompile/VfrCompile.exe" ]; then cp -f "$E/BaseTools/Source/C/VfrCompile/VfrCompile.exe" "$E/BaseTools/Bin/Win32/"; fi
rm -rf "$N"; mkdir -p "$N"
( cd "$N" && tar --force-local -xzf "$B/nsp.tar.gz" --strip-components=1 )
( cd "$N" && git init -q . )
cd "$N"
for f in "$P"/*.patch; do
  base=$(basename "$f")
  case "$base" in *-cleanonly.patch) [ "$CLEAN" = 1 ] || continue ;; esac
  case "$base" in *-win11only.patch) [ "$WIN11" = 1 ] || continue ;; esac
  case "$base" in *-gputestonly.patch) [ "$GPUTEST" = 1 ] || continue ;; esac
  case "$base" in *-gpudisplayonly.patch) [ "$GPUDISPLAY" = 1 ] || continue ;; esac
  if ! git apply --whitespace=nowarn "$f" >/dev/null 2>&1; then echo "PATCH-WARN $base"; fi
done
(cd /c/b && python3 apply-sd-dsdt.py)
if [ "$CPU_MHZ" != 1785 ]; then
  sed -i "s|#define CPU_PLLX_NEW .*|#define CPU_PLLX_NEW           $CPU_PLLX     // override: $CPU_MHZ MHz|" Drivers/SdMmcDxe/SdMmc.c
  sed -i "s|#define CPU_VOUT_NEW .*|#define CPU_VOUT_NEW           $CPU_VOUT          // override voltage|" Drivers/SdMmcDxe/SdMmc.c
  sed -i "s|#define CPU_VOUT_MAX_OK .*|#define CPU_VOUT_MAX_OK        $CPU_VOUT|" Drivers/SdMmcDxe/SdMmc.c
fi
cat > Include/FwReleaseInfo.h <<EOF
#ifndef __SMBIOS_RELEASE_INFO_H__
#define __SMBIOS_RELEASE_INFO_H__
#undef __IMPL_COMMIT_ID__
#define __IMPL_COMMIT_ID__ "local"
#undef __RELEASE_DATE__
#define __RELEASE_DATE__ "12/13/2026"
#endif
EOF
rm -rf "$E/NintendoSwitchPkg"; cp -r "$N" "$E/NintendoSwitchPkg"
cd "$E"
mkdir -p Conf
cp BaseTools/Conf/tools_def.template Conf/tools_def.txt 2>/dev/null || true
sed -i "s|^DEFINE GCC5_AARCH64_CC_FLAGS .*|DEFINE GCC5_AARCH64_CC_FLAGS         = DEF(GCC49_AARCH64_CC_FLAGS) -std=gnu11 -Wno-error|" Conf/tools_def.txt
sed -i "s|^DEFINE GCC5_AARCH64_CXX_FLAGS .*|DEFINE GCC5_AARCH64_CXX_FLAGS        = DEF(GCC49_AARCH64_CXX_FLAGS) -std=gnu++14 -Wno-error|" Conf/tools_def.txt
cp BaseTools/Conf/target.template Conf/target.txt 2>/dev/null || true
cp BaseTools/Conf/build_rule.template Conf/build_rule.txt 2>/dev/null || true
export WORKSPACE="$E"
export EDK_TOOLS_PATH="$E/BaseTools"
export PYTHONPATH=BaseTools/Source/Python:$B/pyshim
export GCC5_AARCH64_PREFIX="$B/tc/bin/aarch64-none-elf-"
export PATH="$B/bin:$E/BaseTools/Bin/Win32:/c/msys64/mingw64/bin:/usr/bin:/c/msys64/usr/bin:$PATH"
mkdir -p "$B/tmp"
rm -rf Build/NintendoSwitch-AARCH64
export TMP="C:/b/tmp"
export TEMP="$TMP"
export TMPDIR="$TMP"
/c/msys64/usr/bin/python.exe BaseTools/Source/Python/build/build.py -a AARCH64 -b "$TARGET" -t GCC5 -p NintendoSwitchPkg/NintendoSwitch.dsc -n 4 > "$B/uefi-build.log" 2>&1
echo "build_rc=$?"
tail -60 "$B/uefi-build.log"
