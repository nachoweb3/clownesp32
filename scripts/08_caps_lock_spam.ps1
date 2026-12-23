$w = New-Object -ComObject WScript.Shell
for ($i=0; $i -lt 6; $i++) { $w.SendKeys("{CAPSLOCK}"); Start-Sleep -Milliseconds 300 }
