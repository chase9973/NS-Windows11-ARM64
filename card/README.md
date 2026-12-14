# card：卡上负载

把本目录按下面的映射复制到 SD 卡。注意 WINBOOT 在 Switch 里可能是 D:/W: 而不是 B:，所以请按分区标签找，不要硬编码 B:。

| 本目录 | 目标 |
| --- | --- |
| SD/wp11/bl33.bin、bl31.bin | S:\wp11\ |
| SD/bootloader/ini/windows11-arm64.ini | S:\bootloader\ini\ |
| WINBOOT/agent/ | WINBOOT 根目录 \agent |
| WINARM/swagent/ | C:\swagent（W:\swagent） |

说明：

- FINAL 卡只保留一个 Windows 入口：[Windows 11 ARM64 (2.4GHz)]。
- 仓库里的 swagent **没有** nvtsdhc.ok / wifi059.ok 标记，方便首次安装自动运行更新脚本；安装成功后脚本会自己写入标记。若想重跑，删除对应 ok 再重启。
- card/WINBOOT/agent/tools/：disable-gamingoverlay.reg/.ps1（L4D2 弹窗修复）与 stress-1gb.ps1（手动压测）。
- 固件不在仓库内：gpu/*.bin、wifi/brcmfmac*、bt/BCM4356A3.hcd 需按 drivers/FIRMWARE.md 自备到 B:\agent 对应目录。
- w64.cmd 是 WinX 的自动运维脚本；w64-log.txt 会在首次启动时生成。不要删 B:\agent。
- 警告：不要在 Windows 运行时热插拔卡；不要把 2.6GHz loader 与 GPU 一起当日常配置。