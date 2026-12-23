$w = New-Object -ComObject WScript.Shell
Start-Process notepad.exe; Start-Sleep -Seconds 1
$lorem = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. (DEMO)"
foreach ($c in $lorem.ToCharArray()) { $w.SendKeys($c); Start-Sleep -Milliseconds 40 }
