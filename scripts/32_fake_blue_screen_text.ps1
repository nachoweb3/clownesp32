$w = New-Object -ComObject WScript.Shell
Start-Process notepad.exe; Start-Sleep -Seconds 1
$msg = "BLUE SCREEN OF DEATH (BROMA)`nStop code: CLOWN_ESP32_DEMO`nESTO ES SOLO UNA DEMO."
foreach ($c in $msg.ToCharArray()) { $w.SendKeys($c); Start-Sleep -Milliseconds 20 }
