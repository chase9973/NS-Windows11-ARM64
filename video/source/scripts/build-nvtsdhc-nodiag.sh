#!/bin/bash
set -e
export PATH=/usr/bin:/c/msys64/usr/bin:$PATH
SRC="/c/Users/Administrator/Documents/deepseek-harness/default-workspace/switch-win/drivers/drivers/Tegra210Sdhc/src"
OUT=/c/b/nvtsdhc-nodiag
rm -rf "$OUT"; mkdir -p "$OUT"
INC="C:/b/toolchain/wdk/c/Include/10.0.26100.0"
CC=/c/msys64/mingw64/bin/clang-cl.exe
LD=/c/msys64/mingw64/bin/lld-link.exe
FLAGS=(--target=aarch64-pc-windows-msvc /c /kernel /GS- /Gy /Zl /O2 /W4 /WX -Wno-unused-parameter -Wno-microsoft-anon-tag -Wno-ignored-pragma-intrinsic -Wno-pragma-pack -Wno-invalid-token-paste -Wno-unknown-pragmas -Wno-ignored-attributes -Wno-nonportable-include-path /D_ARM64_ /DARM64 /D_WIN64 /DNTDDI_VERSION=0x0A000008 /D_WIN32_WINNT=0x0A00 /DWINVER=0x0A00 /DPOOL_NX_OPTIN=1 /DNV_DIAG_STOP=0 "/imsvc$INC/km/crt" "/imsvc$INC/km" "/imsvc$INC/shared" "/imsvcC:/b/toolchain/sdk/c/Include/10.0.26100.0/shared")
for src in "$SRC/nvtsdhc.c" "/c/Users/Administrator/Documents/deepseek-harness/default-workspace/switch-win/drivers/tools/kmdf_support.c"; do
  obj="$OUT/$(basename "$src" .c).obj"
  "$CC" "${FLAGS[@]}" "/Fo$obj" -- "$src"
done
LIBDIR="C:/b/toolchain/wdk/c/Lib/10.0.26100.0/km/ARM64"
"$LD" /nologo /driver /subsystem:native,10.0 /machine:arm64 /entry:DriverEntry /nodefaultlib /release /opt:ref /opt:icf /tsaware:no /section:.text,ERP /section:.rdata,RP /section:.data,RWP /section:.pdata,RP /section:INIT,ERD "/out:$OUT/nvtsdhc.sys" "$OUT/nvtsdhc.obj" "$OUT/kmdf_support.obj" "$LIBDIR/sdport.lib" "$LIBDIR/ntoskrnl.lib" "$LIBDIR/hal.lib" "$LIBDIR/ntstrsafe.lib" "$LIBDIR/bufferoverflowfastfailk.lib"
cp -f "/c/Users/Administrator/Documents/deepseek-harness/default-workspace/switch-win/drivers/drivers/Tegra210Sdhc/nvtsdhc.inf" "$OUT/"
echo BUILT
ls -l "$OUT/nvtsdhc.sys"
