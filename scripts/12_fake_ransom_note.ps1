$w = New-Object -ComObject WScript.Shell
Start-Process notepad.exe; Start-Sleep -Seconds 1
$msg = "TUS ARCHIVOS HAN SIDO CIFRADOS (BROMA)`nEnvia 0 BTC a esta direccion: (no hay direccion)`nESTO ES SOLO UNA DEMO PARA EL CANAL."
foreach ($c in $msg.ToCharArray()) { $w.SendKeys($c); Start-Sleep -Milliseconds 20 }
