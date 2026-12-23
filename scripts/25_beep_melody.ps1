$notes = @(262,294,330,349,392,440,494,523)
foreach ($n in $notes) { [Console]::Beep($n,150); Start-Sleep -Milliseconds 50 }
