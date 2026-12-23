$w = New-Object -ComObject WScript.Shell
for ($i=0; $i -lt 10; $i++) { $w.SendKeys([char]174); Start-Sleep -Milliseconds 100 }
