#!/bin/bash
set -e
export PATH=/usr/bin:/c/msys64/usr/bin:$PATH
D="/c/Users/Administrator/Documents/deepseek-harness/default-workspace/switch-win/drivers/drivers/SwitchWifi"
rm -rf /c/b/wifi-build; mkdir -p /c/b/wifi-build
cd "$D"
"C:/Users/Administrator/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe" tools/check-core.py --build-only \
  --cc "C:/msys64/mingw64/bin/clang.exe" \
  --wdk-include "C:/b/toolchain/wdk/c/Include/10.0.26100.0" \
  --sdk-include "C:/b/toolchain/sdk/c/Include/10.0.26100.0" \
  --out "C:/b/wifi-build/obj" > /c/b/wifi-build/build.log 2>&1
echo BUILD_RC=$?
tail -8 /c/b/wifi-build/build.log
