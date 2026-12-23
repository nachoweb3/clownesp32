$w = New-Object -ComObject WScript.Shell
Start-Process cmd.exe; Start-Sleep -Seconds 1
$cmds = @("echo [ACCESO CONCEDIDO]","echo Borrando sistema... (BROMA)","echo ESTO ES UNA DEMO")
foreach ($c in $cmds) { $w.SendKeys("$c{ENTER}"); Start-Sleep -Milliseconds 600 }
