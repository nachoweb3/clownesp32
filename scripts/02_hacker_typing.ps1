$w = New-Object -ComObject WScript.Shell
Start-Process notepad.exe; Start-Sleep -Seconds 1
$text = "ACCESO CONCEDIDO`nInfiltrando sistema...`nESTO ES SOLO UNA DEMO."
foreach ($c in $text.ToCharArray()) { $w.SendKeys($c); Start-Sleep -Milliseconds (Get-Random -Min 30 -Max 110) }
