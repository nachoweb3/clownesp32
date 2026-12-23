$w = New-Object -ComObject WScript.Shell
Start-Process notepad.exe; Start-Sleep -Seconds 1
$phrase = "Hola... soy tu PC... y tengo algo que decirte... (demo)"
foreach ($c in $phrase.ToCharArray()) { $w.SendKeys($c); Start-Sleep -Milliseconds 250 }
