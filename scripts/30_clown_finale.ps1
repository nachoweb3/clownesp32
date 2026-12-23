# Combina varias bromas para un final de video
Start-Process "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
Start-Sleep -Seconds 2
[Console]::Beep(880,300)
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.MessageBox]::Show("Gracias por ver el canal!`nSuscribete y dale like.","CLOWN ESP32","OK","Information")
