Add-Type -AssemblyName System.Windows.Forms
$f = New-Object System.Windows.Forms.Form
$f.WindowState = "Maximized"; $f.FormBorderStyle = "None"; $f.BackColor = [System.Drawing.Color]::Blue; $f.TopMost = $true
$l = New-Object System.Windows.Forms.Label
$l.Text = ":(`nTu PC se encontro con un problema y debe reiniciarse.`nSOLO UNA DEMO - presiona ESC."
$l.ForeColor = [System.Drawing.Color]::White
$l.Font = New-Object System.Drawing.Font("Segoe UI", 24)
$l.AutoSize = $true; $l.Location = New-Object System.Drawing.Point(80,80)
$f.Controls.Add($l)
$f.KeyPreview = $true
$f.Add_KeyDown({ if ($_.KeyCode -eq [System.Windows.Forms.Keys]::Escape) { $f.Close() } })
[void]$f.ShowDialog()
