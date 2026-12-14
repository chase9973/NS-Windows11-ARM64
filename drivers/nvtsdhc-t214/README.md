# nvtsdhc T214 SDR104（0.4.0.5，full-card）

本目录是 Switch V2（Mariko/T214）最终使用的 SD 主机驱动包：

- nvtsdhc.sys：0.4.0.5，36320 字节；SHA256 开头 D88CFBFF88EFA47C
- nvtsdhc.inf / nvtsdhc.cat：测试签名包
- source/：完整修改源码（GPL-2.0，来自 WinX drivers/Tegra210Sdhc）
- build-nvtsdhc-t214b.sh：复现构建脚本

## 为什么必须 T214

早先使用默认的 T210 安全路径（NV_T210_SAFE_BRINGUP，ADMA2 32-bit）在 1GB 写入压测时：设备识别 OK 后、写满 128MB 前系统瞬时崩溃/蓝屏，日志尾部变成 NUL；多次 Steam 负载也表现为 0x1E / F7 / 黑屏。

换用 T214 SDR104 后，同一压测完成：1024MB 写入 38.4s、读回 1s、SHA256 一致、无崩溃。因此发布包固定 T214 配置。

## 构建配置

- NV_T214_SDR104=1
- NV_T214_DDR200=0
- NV_T214_CRASHDUMP=0（关闭 crashdump 路径，详见“限制”）
- NV_DIAG_STOP=0
- 不启用 NV_T210_LITE_WINARM_WRITE / WINARM 限制，full-card
- 与 T210 安全路径不同，走 3.3V → 1.8V、SDR104 调谐

源码修改（相对上游）：

1. nvtsdhc.h：NV_T214_CRASHDUMP 改为可由命令行覆盖（#ifndef），本构建传 0。
2. t214_sdmmc.h：移除 T214Power 中对 LiteForgetCard 的调用（full-card 启用 WINARM 时才定义该函数）。
3. 构建加 -Wno-unused-function（关闭 T214InheritedClockKhz 未使用告警）。
4. 不启用 WINARM 限制，不生成 winarm-target.h。

## 安装

- 不需要 CriticalDeviceDatabase（CDDB）。旧 update-nvtsdhc.cmd 曾写 CDDB，会导致 0x7B；本仓库脚本已删除。
- 需要 boot-start：Start=0、BootFlags=8、Group=System Bus Extender、Start=0（boot start）。
- 安装脚本：B:\agent\sdtest\update-nvtsdhc.cmd
- 验证：Get-CimInstance Win32_SystemDriver -Filter "Name='nvtsdhc'"；StartMode 应为 Boot；设备 ACPI\NVDA0101 状态 OK。
- 若 0x7B：删除 CDDB、用 DISM 离线安装、确认 System32\nvtsdhc.sys 为 0.4.0.5（D88C...）。

## 限制

- NV_T214_CRASHDUMP=0：T214 的 crashdump 路径未启用，蓝屏时 dump 不保证生成；AutoReboot 仍可工作。
- T214 SDR104 在本机通过 1GB 压测和日常使用，但未做 Lite 上那种 7 万次 ADMA 长稳统计。
- 不要与 PIO / T210 / 旧 oem 包混用；确认实际加载的是 0.4.0.5。
- 源码中的构建脚本路径按 /c/b 布局写死，见 docs/构建说明.md 调整。