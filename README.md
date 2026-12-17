# Switch V2 · Windows 11 ARM64（2.4GHz + GPU + T214 SD）

**作者：秋实chasE** · 硬件：Nintendo Switch V2（HAC-001-01 / Mariko T210B01 / Iowa）· Windows 11 ARM64（22621）

项目目前仍在改进 下一步将做出可在Windows电脑上运行的一键式安装程序 敬请期待 

这是一个把 Switch V2 跑成「完整 Windows 11 桌面」的集成仓库：2.4GHz CPU、WDDM GPU 硬件加速、T214 SD 驱动、风扇控制、Joy-Con 手柄、WiFi/蓝牙/音频，以及页面文件、崩溃转储、测试签名和自动运维脚本。

> 本仓库是**在 WinX / Windows-for-Switch-Drivers 基础上的集成层**，不是从零制作 Windows 镜像的完整安装器。开始前请先按 [安装教程](安装教程.md) 准备好可启动的 WinX Windows 11 ARM64 系统。

## 最终验证配置

| 项目 | 最终值 |
| --- | --- |
| CPU | **2.4GHz**（PLLX 0x00007D02，VOUT 0xC8，2400MHz） |
| 内存 | 1600MHz / LPDDR4X-3200，未超频 |
| GPU | GM20B，KMD 0.1.0.161 + tgd3d UMD + NVK ICD，ACPI SWOA0F01 |
| SD 卡 | T214 SDR104 **nvtsdhc 0.4.0.5**（full-card，boot-start） |
| 页面文件 | C:\pagefile.sys 512MB，固定盘语义 |
| 风扇/HID | switchfan 1.0.0.39、GPIO/I2C、switchjoycon |
| 无线 | switchwifi 0.5.9，蓝牙/音频/电池/触控由 WinX agent 管理 |
| 引导 | Hekate L4T → BL31 → shim → UEFI（GPU + DSDT 修复）→ Windows |
| 入口 | 单一 Windows 入口：[Windows 11 ARM64 (2.4GHz)] |

## 实测结果（2026-12-15）

- **2.4GHz + GPU 开启**：桌面、驱动、GPU 自动就绪，稳定；最终采用。
- **2.6GHz + GPU 关闭**：稳定。
- **2.6GHz + GPU 开启**：打开 Steam / 待机不到 1 分钟出现蓝屏/黑屏（无有效 dump），**不可作为稳定档**。
- **T214 nvtsdhc 1GB 压力测试**：写入 1024MB 用时 38.4s，读回 1s，SHA256 一致（match=True），未崩溃。
- **T210 安全路径 nvtsdhc**：1GB 写入在 128MB 前瞬时崩溃/死机，已弃用。
- **页面文件**：W:\pagefile.sys 512MB 正常生成，TempPageFile 清除，启动弹窗消失。
- **窗口/游戏**：2.4GHz 下 Steam 可启动；L4D2 打开时出现 ms-gamingoverlay 弹窗（本包提供注册表修复）。**Steam 长时间下载、游戏内长时间运行未做完整回归**，请自行压测，详见“已验证 / 未验证”。

### 为什么最终是 2.4GHz 而不是 2.6GHz

不是“2.6GHz 单独不行”，也不是“GPU 单独坏”：

1. 2.6GHz + GPU 关闭：稳。
2. 2.4GHz + GPU 开启：稳。
3. 2.6GHz + GPU 开启：崩。

结论是 **2.6GHz 与 GPU 同时开启时供电/时序余量不足**。因此发布包固定 2.4GHz；2.6GHz 的 loader 构建参数保留在构建脚本里，供有条件的机器自行试验，但不在支持范围内。

## 目录结构

~~~
README.md                    本文件
安装教程.md / 安装教程.txt   纯文字安装教程
NOTICE.md                    第三方组件、许可、缺失固件说明
LICENSE                      GPL-2.0（本项目集成代码；上游组件见 NOTICE）
loader/wp11/                 最终 2.4GHz + GPU + DSDT/pagefile 修复 loader
loader/bootloader/ini/       Hekate 入口 ini
loader/build/                UEFI 构建脚本、补丁、DSDT 后处理、repack
card/WINBOOT/agent/          复制到 WINBOOT 根目录 \agent
card/WINARM/swagent/         复制到 Windows C:\swagent
card/SD/                     复制到 SD 卡对应位置（wp11、bootloader/ini）
drivers/nvtsdhc-t214/        T214 SDR104 nvtsdhc 0.4.0.5 + 源码 + 构建脚本
drivers/gpu/                 GPU 包（不含 NVIDIA 固件，见 FIRMWARE.md）
drivers/wifi/                switchwifi 0.5.9/旧包工具（不含 BCM 固件）
drivers/fan/ joycon/ audio/ bt/ arm64/   其余驱动包
drivers/source/              WinX drivers 源码（GPL-2.0）
drivers/FIRMWARE.md          必须自备的固件清单、SHA256、来源
tools/                       压力测试、ms-gamingoverlay 修复
docs/                        架构、验证记录、故障排查、构建说明
video/                       最终 2.4GHz 视频、封面、发布文案、字幕、分镜源文件
~~~

## 快速开始

1. 准备：Switch V2（Mariko）、128GB microSD、Hekate、可启动的 WinX Windows 11 ARM64 基础系统、读卡器、USB-C 充电器。
2. 通读 [安装教程.md](安装教程.md)，按顺序操作。
3. 最小文件映射：

| 仓库 | 目标 |
| --- | --- |
| loader/wp11/bl31.bin、bl33.bin | S:\wp11\ |
| loader/bootloader/ini/windows11-arm64.ini | S:\bootloader\ini\ |
| card/WINBOOT/agent/ | WINBOOT 根目录 \agent |
| card/WINARM/swagent/ | C:\swagent |
| drivers/FIRMWARE.md 中的固件 | 对应 B:\agent\gpu、wifi、bt 目录 |

4. 开机后按教程安装 T214 nvtsdhc、GPU、WiFi、风扇/Joy-Con，设置 pagefile，重启验收。
5. 运行压力测试与游戏测试。

## 已验证 / 未验证

**已验证**

- T214 nvtsdhc 1GB 写入/读回/SHA256 校验；多次重启后 SD 启动正常。
- 页面文件创建、AutoReboot、固定盘语义（DSDT _RMV Zero + CARD 子设备）。
- 2.4GHz + GPU 桌面稳定；2.6GHz + GPU 复现崩溃；2.6GHz GPU-off 稳定。
- GPU 三层链路（KMD / UMD / ICD）与 DWM 合成。
- 风扇、Joy-Con、WiFi 0.5.9、音频等沿用 WinX 已验证驱动，并在本机启动。

**未验证 / 已知限制**

- Steam 长时间下载、L4D2 长时间游戏未做完整回归。
- T214 构建关闭了 crashdump 路径（NV_T214_CRASHDUMP=0），崩溃转储未验证成功。
- GPU KMD 仍属实验性，启动早期可能出现 0x1B0 / watchdog；页面文件修好后本机未再新增。
- 风扇温度传感器读取错误 0xC00000B5；手动调速与背光可用。
- 任务管理器“磁盘活动”可能恒为 0（可移动盘计数器显示问题）；以压力测试日志为准。
- 2.6GHz + GPU 明确不支持；2.6GHz 可能导致数据损坏/黑屏。
- 本仓库不包含 Windows 镜像/授权、Nintendo/Broadcom/NVIDIA 固件、Steam 游戏、测试证书私钥。

## 视频

- 成片：video/Windows11_SwitchV2_6min_秋实chasE_最终版_2.4GHz.mp4（6:00.49，1080p30，33MB）
- SHA256：846b886bf69a3dab065be206c0b4e7efc8dc7ec5b68bf84c0ea19517a139ba1a
- 封面：video/cover.jpg；发布文案：video/发布文案.md；分镜与源文件：video/source/
- 作者：秋实chasE；无测试名单/免责声明页。

## 发布到 GitHub

~~~bash
cd Switch-V2-Windows-11-ARM64
git init -b main
git add .
git commit -m "Switch V2 Windows 11 ARM64: stable 2.4GHz + GPU + T214 SD"
git remote add origin https://github.com/<你的账号>/Switch-V2-Windows-11-ARM64.git
git push -u origin main
~~~

仓库约 95MB，其中视频 33MB；GitHub 单文件限制 100MB，无需 LFS。固件、Windows 镜像、私钥已被排除；发布前请再确认 .gitignore 与 NOTICE.md。

## 致谢

- [ruje0504-2/winx](https://github.com/ruje0504-2/winx)：UEFI、WinX 基础系统、agent 与启动链。
- [ruje0504-2/Windows-for-Switch-Drivers](https://github.com/ruje0504-2/Windows-for-Switch-Drivers)：Tegra210Sdhc / SwitchWifi / SwitchFan / JoyCon 等驱动与文档。
- [ruje0504-2/mesa-switch-woa](https://github.com/ruje0504-2/mesa-switch-woa)：mesa/NVK、tgd3d 与 GM20B WDDM 实验路径。
- [CTCaer/hekate](https://github.com/CTCaer/hekate)、[CTCaer/switch-l4t-kernel-4.9](https://github.com/CTCaer/switch-l4t-kernel-4.9)、switchroot/nx-firmware。
- 以及 EDK2、Mesa、NVK、Linux/NVIDIA 固件等上游项目。

## 许可

本项目新增的集成脚本、补丁、文档与修改以 **GPL-2.0** 发布；上游组件保留各自许可（WinX / drivers 为 GPL-2.0，EDK2 为 BSD-2-Clause-Patent，Mesa/NVK 为 MIT 等）。固件、Windows 与第三方工具不在仓库内，详见 [NOTICE.md](NOTICE.md)。

本项目与 Nintendo、Microsoft、NVIDIA、Broadcom 无关联；仅供个人研究、备份与学习使用。请使用自己合法持有的 Windows 授权和主机固件。