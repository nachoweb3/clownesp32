Add-Type -AssemblyName System.Windows.Forms
$f = New-Object System.Windows.Forms.Form
$f.WindowState = "Maximized"; $f.FormBorderStyle = "None"; $f.BackColor = [System.Drawing.Color]::Black; $f.TopMost = $true
$l = New-Object System.Windows.Forms.Label
$l.Text = "🤡"
$l.Font = New-Object System.Drawing.Font("Segoe UI Emoji", 200)
$l.AutoSize = $true; $l.Location = New-Object System.Drawing.Point(300,100)
$f.Controls.Add($l)
$f.KeyPreview = $true
$f.Add_KeyDown({ if ($_.KeyCode -eq [System.Windows.Forms.Keys]::Escape) { $f.Close() } })
[void]$f.ShowDialog()
