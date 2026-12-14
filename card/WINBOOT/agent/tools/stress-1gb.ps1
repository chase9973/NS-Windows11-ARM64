$ErrorActionPreference='Continue'
$log='C:\swagent\sdtest-stress.log'
function L($s){ Add-Content -Path $log -Value ("[" + (Get-Date -Format 'HH:mm:ss') + "] " + $s) }
L "=== stress start ==="
try {
  $d=Get-PnpDevice -InstanceId 'ACPI\NVDA0101\0' -ErrorAction SilentlyContinue
  L ("device: " + $d.Status + " | " + $d.FriendlyName)
  $svc=Get-CimInstance Win32_SystemDriver -Filter "Name='nvtsdhc'" -ErrorAction SilentlyContinue
  L ("service: " + $svc.State + " start=" + $svc.StartMode + " path=" + $svc.PathName)
} catch { L ("enum error: " + $_.Exception.Message) }
New-Item -ItemType Directory -Force -Path 'C:\swagent\sdtest' | Out-Null
$path='C:\swagent\sdtest\big.bin'
$size=1GB; $chunk=1MB
try {
  $sw=[Diagnostics.Stopwatch]::StartNew()
  $fs=[IO.File]::Create($path)
  $rng=[Security.Cryptography.RandomNumberGenerator]::Create()
  $buf=New-Object byte[] $chunk; $rng.GetBytes($buf)
  $written=0
  while($written -lt $size){ $n=[Math]::Min($chunk,$size-$written); $fs.Write($buf,0,$n); $written+=$n; if($written % (128MB) -eq 0){ $fs.Flush($true); L ("write " + [int]($written/1MB) + " MB") } }
  $fs.Flush($true); $fs.Close(); $sw.Stop(); L ("write done " + [int]($size/1MB) + " MB in " + [math]::Round($sw.Elapsed.TotalSeconds,1) + "s")
  $w=(Get-FileHash $path -Algorithm SHA256).Hash
  L ("write sha " + $w.Substring(0,16))
  $sw.Restart(); $fs=[IO.File]::OpenRead($path); $rb=New-Object byte[] $chunk; $read=0
  while(($r=$fs.Read($rb,0,$chunk)) -gt 0){ $read+=$r; if($read % (128MB) -lt $chunk){ L ("read " + [int]($read/1MB) + " MB") } }
  $fs.Close(); $sw.Stop(); L ("read done " + [int]($read/1MB) + " MB in " + [math]::Round($sw.Elapsed.TotalSeconds,1) + "s")
  $r=(Get-FileHash $path -Algorithm SHA256).Hash
  L ("read sha " + $r.Substring(0,16)); L ("match=" + ($w -eq $r))
  Remove-Item $path -Force -ErrorAction SilentlyContinue
  L "OK"
  Set-Content -Path 'C:\swagent\sdtest-stress.done' -Value 'ok'
} catch { L ("ERROR: " + $_.Exception.Message) }
L "=== stress end ==="
