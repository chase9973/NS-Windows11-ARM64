# tools：手动工具

## disable-gamingoverlay.reg / .ps1

修复打开 L4D2 等游戏时的“需要使用新应用以打开此 ms-gamingoverlay 链接”。

- 双击 .reg 合并，或管理员 PowerShell 运行 .ps1。
- 原理：在当前用户注册 ms-gamingoverlay 协议，指向 cmd.exe /c exit 的空处理程序。
- 还原：Remove-Item 'HKCU:\Software\Classes\ms-gamingoverlay' -Recurse -Force。
- 不安装 Xbox Game Bar；如果愿意也可从商店安装。

## stress-1gb.ps1

1GB 写入/刷盘/读回/SHA256 校验；日志 C:\swagent\sdtest-stress.log，完成标记 C:\swagent\sdtest-stress.done。

~~~powershell
powershell -ExecutionPolicy Bypass -File B:\agent\tools\stress-1gb.ps1
~~~

- 不会开机自动运行；最终卡已移除自动压测。
- 128MB 前崩溃：检查 nvtsdhc 是否为 T214 0.4.0.5。
- 通过后建议再跑 Steam 下载与游戏测试。