$w = New-Object -ComObject WScript.Shell
Start-Process notepad.exe; Start-Sleep -Seconds 1
$art = @"
   _____ _                 _ 
  / ____| |               | |
 | |    | | ___  _   _  __| |
 | |    | |/ _ \| | | |/ _` |
 | |____| | (_) | |_| | (_| |
  \_____|_|\___/ \__,_|\__,_|
        CLOWN ESP32 DEMO
"@
foreach ($c in $art.ToCharArray()) { $w.SendKeys($c); Start-Sleep -Milliseconds 15 }
