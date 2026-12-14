# NOTICE / 第三方组件与许可

本项目是个人研究项目，与 Nintendo、Microsoft、NVIDIA、Broadcom、Valve 均无关联。

## 本项目

- 集成脚本、补丁、DSDT 后处理、文档、安装教程、视频与验证记录：作者 **秋实chasE**，以 **GPL-2.0** 发布（见 LICENSE）。
- 本项目的 loader 构建包含 EDK2 / NintendoSwitchPkg 代码与 WinX 补丁；EDK2 部分适用 BSD-2-Clause-Patent，WinX 补丁适用 GPL-2.0。版权归各上游作者。
- 本项目修改的 nvtsdhc（T214 full-card，0.4.0.5）源码在 drivers/nvtsdhc-t214/source/；上游 Tegra210Sdhc 为 GPL-2.0。

## 上游项目

| 项目 | 用途 | 许可 |
| --- | --- | --- |
| ruje0504-2/winx | UEFI / WinX 基础系统 / agent / 启动链 | GPL-2.0 |
| ruje0504-2/Windows-for-Switch-Drivers | Tegra210Sdhc、SwitchWifi、SwitchFan、JoyCon、GPIO/I2C、音频/蓝牙/电池等 | GPL-2.0 |
| ruje0504-2/mesa-switch-woa | Mesa/NVK、tgd3d、GM20B WDDM KMD 与 UMD | 见上游（Mesa/NVK 为 MIT 等） |
| CTCaer/hekate | 引导菜单 | GPL-2.0（不随仓库分发） |
| CTCaer/switch-l4t-kernel-4.9、switchroot/nx-firmware | WiFi/BT 固件来源（不随仓库分发） | 见上游 |
| EDK2 / NintendoSwitchPkg | UEFI | BSD-2-Clause-Patent 及上游条款 |
| Microsoft Windows Driver Kit | Inf2Cat.exe / DLL（测试签名工具） | Microsoft 许可；不适用本仓库 GPL |

## GPL 源码对应

- 仓库分发 nvtsdhc 0.4.0.5：源码见 drivers/nvtsdhc-t214/source/，构建脚本见 drivers/nvtsdhc-t214/build-nvtsdhc-t214b.sh。
- 仓库分发 WinX drivers 的二进制/源码：对应源码见 drivers/source/（WinX drivers 上游），许可见 drivers/LICENSE-WinX.txt。
- GPU/UMD/NVK 二进制来自 mesa-switch-woa；源码与构建见 https://github.com/ruje0504-2/mesa-switch-woa 。
- 若你是上游作者并认为某文件不应被分发，请开 Issue，我们会移除。

## 不包含的内容

- Microsoft Windows 11 镜像、授权、激活工具；Steam/游戏文件。
- Nintendo 密钥、Nintendo/Broadcom/NVIDIA 固件（见 drivers/FIRMWARE.md 自带清单）。
- 测试证书私钥（.pfx/.pvk）；仓库仅含公开证书。
- 个人卡镜像、存档、WiFi 配置、日志与崩溃转储。
- 任何测试者名单；视频与文档中没有免责声明/测试者署名。

## 固件与商标

NVIDIA、Tegra、Broadcom、Nintendo Switch、Windows、Steam 等名称/商标归各自权利人。固件仅应从你合法持有的设备或官方/上游渠道获取；本仓库不提供规避版权保护的内容。

## 安全提示

- 本包需要 testsigning / nointegritychecks；测试证书的私钥由作者/你的本机持有，拿到私钥的人可以给内核驱动签名。不要信任来源不明的证书或驱动。
- 2.6GHz + GPU 已复现黑屏/蓝屏，发布配置固定 2.4GHz；超频有风险。
- 所有操作自担风险，先备份卡。