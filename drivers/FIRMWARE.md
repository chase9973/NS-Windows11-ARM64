# 必须自备的固件清单

本仓库不包含 Nintendo / Broadcom / NVIDIA 的固件。缺少这些文件时，WiFi、蓝牙、GPU 无法工作。请使用自己合法持有的主机/固件副本。以下 SHA256 为 2026-12-15 验证机上的值。

## GPU（KMD 0.1.0.161 配套）

放到 B:\agent\gpu\（与 tegragpurender.inf 同目录）。w64.cmd 会整目录复制到 C:\swagent\gpu。

| 文件 | 大小 | SHA256 |
| --- | ---: | --- |
| NETB_img.bin | 70502 | 5b285e5de99b935c2619e54b1656b8a2f271ba845e80952faadfd09960d6eea3 |
| fecs.bin | 528 | 6b5a3ce1f2fd1381b8aed500e0d034561a8b3054e7702e8447e12fcde7978253 |
| fecs_sig.bin | 108 | 0cca8b6fb18bdc660ad65970f54ec9dd5c51ae9d9ab68244b1c4dc017f6248fc |
| gpccs.bin | 528 | 97bda367d2b2cffa98b8084dae7803233474e439d1bdf6edc4029b405695f7ba |
| gpmu_ucode_desc.bin | 652 | e76b29528f63ab09ce85e91767c8a3fa5dc6a4704c7ca0efb1faf095f1faf76b |
| gpmu_ucode_image.bin | 47872 | 1e14af6fb9760cfb37c95199bbbb2c01f51ba1ad6b56104a27beac137368e699 |
| nv_acr_ucode_prod.bin | 19200 | 594a6ceed45aefd6c92b9e9089bae2bcee8db5730fa9cffaebe443eb8655a772 |
| pmu_bl.bin | 1280 | 364cf184d6f3ae0130ae449748e688d76bba3e33de2704ca536a5144751f12e1 |
| pmu_sig.bin | 76 | de3aab7bf47484ce8b8cf4f66de551e43f06d8f3db177bf9e5aaf1b653a5c132 |

来源：WinX / Windows-for-Switch-Drivers / mesa-switch-woa 的 GM20B GPU 包（NVIDIA tegra21x 固件）。版本必须与 KMD 0.1.0.161 配套；不要混用不同 KMD 的固件。

## WiFi（BCM4356）

放到 B:\agent\wifi\：

| 文件 | 大小 | SHA256 |
| --- | ---: | --- |
| brcmfmac4356A3-pcie.bin | 583641 | 32a16e7b4391ccd248d3677c17cde940f398aaaaa6163571fcbff2bbee026ade |
| brcmfmac4356A3-pcie.txt | 2886 | cf70ebd882da79023102408520b59370c9308190da2222bee1774ad1efeb9019（本机板文件；请自行生成/替换 macaddr） |

来源见 B:\agent\wifi\ADD_THESE_FILES.txt：CTCaer/switch-l4t-kernel-4.9 的 brcmfmac4356A3-pcie.bin.ihex（转二进制）和 switchroot/nx-firmware 的 board 文件。board 文件里的 macaddr 请改成随机本地管理地址（02:xx:xx:xx:xx:xx 等）。

## 蓝牙（BCM4356）

放到 B:\agent\bt\：

| 文件 | 大小 | SHA256 |
| --- | ---: | --- |
| BCM4356A3.hcd | 39008 | 761a2c26f2bce5b0c4ed6efa8a3dc07e0ccea1dcd284e82cbfdb421907d27cab |

来源：CTCaer/switch-l4t-kernel-4.9 的 BCM4356A3.hcd.ihex（转二进制），见 B:\agent\bt\ADD_THESE_FILES.txt。

## 其他依赖

- B:\agent\wifi\inf2cat\：WDK 的 Inf2Cat.exe 和 DLL，用于给测试驱动生成 .cat；仓库内保留了一份便于离线使用，也可用你自己的 WDK 替换。
- B:\agent\test.crt、B:\agent\sdtest\PC-Root.cer、PC-Signer.cer：公开测试证书（只有公钥）；私钥不在仓库。
- Windows 11 ARM64 镜像和授权、Steam 游戏文件、存档：不包含。

## 校验

~~~powershell
Get-FileHash B:\agent\gpu\*.bin -Algorithm SHA256 | Format-Table Hash,Path -Auto
Get-FileHash B:\agent\wifi\brcmfmac4356A3-pcie.bin -Algorithm SHA256
Get-FileHash B:\agent\bt\BCM4356A3.hcd -Algorithm SHA256
~~~