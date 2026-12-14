@echo off

setlocal

if exist C:\swagent\nvtsdhc.ok goto :eof

set FD=%~dp0

set LOG=C:\swagent\nvtsdhc.log

echo ==== %date% %time% >> "%LOG%"

certutil -addstore -f Root "%FD%PC-Root.cer" >> "%LOG%" 2>&1

certutil -addstore -f TrustedPublisher "%FD%PC-Signer.cer" >> "%LOG%" 2>&1

if not exist C:\Windows\System32\drivers mkdir C:\Windows\System32\drivers

copy /y "%FD%nvtsdhc.sys" C:\Windows\System32\drivers\nvtsdhc.sys >> "%LOG%" 2>&1

if exist C:\swagent\sdtest rmdir /s /q C:\swagent\sdtest

mkdir C:\swagent\sdtest

copy /y "%FD%nvtsdhc.sys" C:\swagent\sdtest\ >> "%LOG%" 2>&1

copy /y "%FD%nvtsdhc.inf" C:\swagent\sdtest\ >> "%LOG%" 2>&1

copy /y "%FD%nvtsdhc.cat" C:\swagent\sdtest\ >> "%LOG%" 2>&1

pnputil /add-driver C:\swagent\sdtest\nvtsdhc.inf /install >> "%LOG%" 2>&1

reg add "HKLM\SYSTEM\CurrentControlSet\Services\nvtsdhc" /v Type /t REG_DWORD /d 1 /f >> "%LOG%" 2>&1

reg add "HKLM\SYSTEM\CurrentControlSet\Services\nvtsdhc" /v Start /t REG_DWORD /d 0 /f >> "%LOG%" 2>&1

reg add "HKLM\SYSTEM\CurrentControlSet\Services\nvtsdhc" /v ErrorControl /t REG_DWORD /d 1 /f >> "%LOG%" 2>&1

reg add "HKLM\SYSTEM\CurrentControlSet\Services\nvtsdhc" /v ImagePath /t REG_EXPAND_SZ /d "\SystemRoot\System32\drivers\nvtsdhc.sys" /f >> "%LOG%" 2>&1

reg add "HKLM\SYSTEM\CurrentControlSet\Services\nvtsdhc" /v Group /t REG_SZ /d "System Bus Extender" /f >> "%LOG%" 2>&1

reg add "HKLM\SYSTEM\CurrentControlSet\Services\nvtsdhc" /v BootFlags /t REG_DWORD /d 8 /f >> "%LOG%" 2>&1

reg add "HKLM\SYSTEM\CurrentControlSet\Services\nvtsdhc\Parameters" /v SdCmdFlags /t REG_BINARY /d 05010601081109190A190D111001110112011701180519051A011B011C012005210526052A0134023502370138012201230524012501 /f >> "%LOG%" 2>&1

reg add "HKLM\SYSTEM\CurrentControlSet\Services\nvtsdhc\Parameters" /v SdAppCmdFlags /t REG_BINARY /d 06010D01160117013301120119011A0126012B012C012D012E012F0130013101 /f >> "%LOG%" 2>&1





sc qc nvtsdhc >> "%LOG%" 2>&1

echo ok > C:\swagent\nvtsdhc.ok

endlocal

