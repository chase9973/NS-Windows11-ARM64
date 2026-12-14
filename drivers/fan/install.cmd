@echo off
set AGENT=%~d0
set FD=%~dp0
if not exist %AGENT%\agent\wifi\inf2cat\Inf2Cat.exe goto :eof
set D=C:\swagent\fan
if exist %D%\installed-v3.ok goto :eof
if exist %D% rmdir /s /q %D%
mkdir %D%
copy /y "%FD%*.*" %D%\ >nul
for %%d in (tegra210gpio tegra210i2c switchfan switchjoycon) do call :one %%d
powershell -NoProfile -ExecutionPolicy Bypass -Command "$w=New-Object -ComObject WScript.Shell; $s=$w.CreateShortcut('C:\Users\Public\Desktop\Switch??????.lnk'); $s.TargetPath='C:\swagent\fan\fanctl.exe'; $s.Save(); $u=Join-Path $env:APPDATA 'Microsoft\Windows\Start Menu\Programs\Startup\SwitchFan.lnk'; $t=$w.CreateShortcut($u); $t.TargetPath='C:\swagent\fan\fanctl.exe'; $t.Save()" >nul 2>&1
pnputil /restart-device "ACPI\SWOA0401\0" >> C:\swagent\fan-install.log 2>&1
pnputil /restart-device "ACPI\SWOA0910\0" >> C:\swagent\fan-install.log 2>&1
pnputil /restart-device "ACPI\SWOA0101\0" >> C:\swagent\fan-install.log 2>&1
pnputil /restart-device "ACPI\SWOA0201\1" >> C:\swagent\fan-install.log 2>&1
echo ok > %D%\installed-v3.ok
goto :eof
:one
%AGENT%\agent\wifi\inf2cat\Inf2Cat.exe /driver:%D% /os:10_NI_ARM64 >nul 2>&1
if not exist %D%\%1.cat exit /b
powershell -NoProfile -ExecutionPolicy Bypass -File %AGENT%\agent\wifi\wifi_sign.ps1 %D%\%1.cat >nul 2>&1
pnputil /add-driver %D%\%1.inf /install >> C:\swagent\fan-install.log 2>&1
echo %1 pnputil %errorlevel% >> C:\swagent\fan-install.log
exit /b
