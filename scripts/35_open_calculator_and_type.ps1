Start-Process calc.exe
Start-Sleep -Seconds 1
$w = New-Object -ComObject WScript.Shell
$w.SendKeys("123456789")
