$k = 'HKCU:\Software\Classes\ms-gamingoverlay'
New-Item $k -Force | Out-Null
Set-ItemProperty $k '(default)' 'URL:ms-gamingoverlay'
New-ItemProperty $k 'URL Protocol' '' -PropertyType String -Force | Out-Null
$c = "$k\shell\open\command"
New-Item $c -Force | Out-Null
Set-ItemProperty $c '(default)' 'cmd.exe /c exit'
Set-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\GameDVR' AppCaptureEnabled 0 -Type DWord -ErrorAction SilentlyContinue
Set-ItemProperty 'HKCU:\System\GameConfigStore' GameDVR_Enabled 0 -Type DWord -ErrorAction SilentlyContinue
