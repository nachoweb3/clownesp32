Add-Type -AssemblyName System.Windows.Forms
$f = New-Object System.Windows.Forms.Form
$f.WindowState = "Maximized"; $f.FormBorderStyle = "None"; $f.BackColor = [System.Drawing.Color]::FromArgb(0,120,215); $f.TopMost = $true
$l = New-Object System.Windows.Forms.Label
$l.Text = "Trabajando en actualizaciones`n0% completado`nNo apagues el equipo.`n(DEMO - pulsa ESC)"
$l.ForeColor = [System.Drawing.Color]::White
$l.Font = New-Object System.Drawing.Font("Segoe UI", 26)
$l.AutoSize = $true; $l.Location = New-Object System.Drawing.Point(100,120)
$f.Controls.Add($l)
$f.KeyPreview = $true
$f.Add_KeyDown({ if ($_.KeyCode -eq [System.Windows.Forms.Keys]::Escape) { $f.Close() } })
[void]$f.ShowDialog()
