# loader：最终引导文件

## 文件

- wp11/bl33.bin：最终 2.4GHz + GPU + DSDT/pagefile 修复 loader（923568 字节）
- wp11/bl31.bin：BL31（45655 字节）
- bootloader/ini/windows11-arm64.ini：Hekate 入口 [Windows 11 ARM64 (2.4GHz)]
- build/：UEFI 构建脚本、补丁、DSDT 后处理与 repack 工具

## 最终构建参数

- CPU_MHZ=2400
- CPU_PLLX=0x00007D02
- CPU_VOUT=0xC8
- GPUTEST=1（GPU ACPI 设备 SWOA0F01）
- GPUDISPLAY=1（显示归属）
- CLEAN=1、WIN11=1
- DSDT 后处理：build/apply-sd-dsdt.py

## DSDT SDC1 关键点

- _HID = NVDA0101
- _CID = NVD0D40
- 控制器 _RMV = Zero
- CARD 子设备：_ADR = 0、_RMV = Zero

这样 Windows 才把启动 SD 当作固定盘，允许在 C: 建 pagefile、生成 dump，并让磁盘计数/分页语义正常。旧 loader 的 _RMV=One / 无 CARD 会导致页面文件弹窗和 GPU/DWM 启动问题。

## 2.6GHz

2.6GHz 参数为 2592 / 0x00008702 / 0xD2，能启动且 GPU-off 稳定，但与 GPU 同开时不稳定（黑屏/蓝屏）。发布包不包含 2.6GHz loader；构建参数保留在 build-uefi.sh 中，自行承担风险。

## 构建

构建脚本中的路径按 /c/b 布局写死（EDK2、nsp.tar.gz、patches、工具链），请按 docs/构建说明.md 调整。不要用旧测试 loader 覆盖最终 wp11，除非你在做对照实验。