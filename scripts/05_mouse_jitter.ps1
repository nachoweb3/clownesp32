Add-Type -AssemblyName System.Windows.Forms
for ($i=0; $i -lt 40; $i++) {
    [System.Windows.Forms.Cursor]::Position = New-Object System.Drawing.Point((Get-Random -Min 100 -Max 900),(Get-Random -Min 100 -Max 700))
    Start-Sleep -Milliseconds 80
}
