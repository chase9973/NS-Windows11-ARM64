@echo off
set AGENT=%~d0
set FD=%~dp0
set D=C:\swagent\wifi
if exist C:\swagent\wifi059.ok goto :eof
if exist %D% rmdir /s /q %D%
mkdir %D%
copy /y "%FD%switchwifi-059.sys" %D%\switchwifi.sys >nul
copy /y "%FD%switchwifi-059.inf" %D%\switchwifi.inf >nul
%AGENT%\agent\wifi\inf2cat\Inf2Cat.exe /driver:%D% /os:10_NI_ARM64 >> C:\swagent\wifi059.log 2>&1
if not exist %D%\switchwifi.cat goto :fail
powershell -NoProfile -ExecutionPolicy Bypass -File %AGENT%\agent\wifi\wifi_sign.ps1 %D%\switchwifi.cat >> C:\swagent\wifi059.log 2>&1
pnputil /add-driver %D%\switchwifi.inf /install >> C:\swagent\wifi059.log 2>&1
pnputil /restart-device "ACPI\SWOA0D01\0" >> C:\swagent\wifi059.log 2>&1
echo ok > C:\swagent\wifi059.ok
goto :eof
:fail
echo fail > C:\swagent\wifi059.fail
