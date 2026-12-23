Add-Type -AssemblyName System.Windows.Forms
$f = New-Object System.Windows.Forms.Form
$f.WindowState = "Maximized"; $f.FormBorderStyle = "None"; $f.BackColor = [System.Drawing.Color]::Black; $f.TopMost = $true
$p = New-Object System.Windows.Forms.ProgressBar
$p.Style = "Marquee"; $p.Location = New-Object System.Drawing.Point(100,200); $p.Size = New-Object System.Drawing.Size(600,40)
$l = New-Object System.Windows.Forms.Label
$l.Text = "Descargando tus archivos... 1%%`n(DEMO - pulsa ESC para salir)"
$l.ForeColor = [System.Drawing.Color]::Lime
$l.Font = New-Object System.Drawing.Font("Consolas", 20)
$l.AutoSize = $true; $l.Location = New-Object System.Drawing.Point(100,120)
$f.Controls.Add($l); $f.Controls.Add($p)
$f.KeyPreview = $true
$f.Add_KeyDown({ if ($_.KeyCode -eq [System.Windows.Forms.Keys]::Escape) { $f.Close() } })
[void]$f.ShowDialog()
