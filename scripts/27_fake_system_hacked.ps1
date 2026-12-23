Add-Type -AssemblyName System.Windows.Forms
$f = New-Object System.Windows.Forms.Form
$f.WindowState = "Maximized"; $f.FormBorderStyle = "None"; $f.BackColor = [System.Drawing.Color]::DarkRed; $f.TopMost = $true
$l = New-Object System.Windows.Forms.Label
$l.Text = "SISTEMA HACKEADO`n(TU PC ESTA BIEN, ES UNA DEMO)`nPulsa ESC"
$l.ForeColor = [System.Drawing.Color]::White
$l.Font = New-Object System.Drawing.Font("Consolas", 30, [System.Drawing.FontStyle]::Bold)
$l.AutoSize = $true; $l.Location = New-Object System.Drawing.Point(120,120)
$f.Controls.Add($l)
$f.KeyPreview = $true
$f.Add_KeyDown({ if ($_.KeyCode -eq [System.Windows.Forms.Keys]::Escape) { $f.Close() } })
[void]$f.ShowDialog()
