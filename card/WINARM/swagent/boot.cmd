@echo off
rem Started by the swagent service on every boot: runs \agent\w64.cmd from the boot partition.
call C:\swagent\findagent.cmd
if defined AGENT if exist %AGENT%:\agent\test.crt (
  certutil -addstore -f Root %AGENT%:\agent\test.crt >nul 2>&1
  certutil -addstore -f TrustedPublisher %AGENT%:\agent\test.crt >nul 2>&1
)
if defined AGENT call %AGENT%:\agent\w64.cmd %AGENT%
if defined AGENT (
  echo ==== DIAG %date% %time% >> %AGENT%:\agent\diag.txt
  pnputil /enum-devices /instanceid "ACPI\SWOA0D01\0" >> %AGENT%:\agent\diag.txt 2>&1
  pnputil /enum-devices /instanceid "ACPI\SWOA0C01\0" >> %AGENT%:\agent\diag.txt 2>&1
  netsh wlan show interfaces >> %AGENT%:\agent\diag.txt 2>&1
  netsh wlan show profiles >> %AGENT%:\agent\diag.txt 2>&1
  powershell -NoProfile -Command "Get-PnpDevice -Class AudioEndpoint -Status OK | Select-Object FriendlyName,Status | Format-Table -Auto | Out-String" >> %AGENT%:\agent\diag.txt 2>&1
)
if defined AGENT if exist %AGENT%:\agent\wifi\update-059.cmd if not exist C:\swagent\wifi059.ok call %AGENT%:\agent\wifi\update-059.cmd
if defined AGENT if exist %AGENT%:\agent\sdtest\update-nvtsdhc.cmd if not exist C:\swagent\nvtsdhc.ok call %AGENT%:\agent\sdtest\update-nvtsdhc.cmd
if defined AGENT if exist %AGENT%:\agent\fan\install.cmd call %AGENT%:\agent\fan\install.cmd
