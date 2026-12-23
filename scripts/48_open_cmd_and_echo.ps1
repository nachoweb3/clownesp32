Start-Process cmd.exe
Start-Sleep -Seconds 1
$w = New-Object -ComObject WScript.Shell
$w.SendKeys("echo Hola desde CLOWN ESP32{ENTER}")
