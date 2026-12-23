$w = New-Object -ComObject WScript.Shell
Start-Process notepad.exe; Start-Sleep -Seconds 1
$w.SendKeys("hunter2")
