# -*- coding: utf-8 -*-
import os

OUT = "scripts"
os.makedirs(OUT, exist_ok=True)

SCRIPTS = []

def add(name, content):
    SCRIPTS.append((name, content))

# 1
add("01_rickroll_tabs.ps1", r'''
$yt = "https://www.youtube.com/watch?v=dQw4w9WgXcQ&list=RDdQw4w9WgXcQ&start_radio=1"
for ($i=0; $i -lt 5; $i++) { Start-Process $yt; Start-Sleep -Milliseconds 350 }
''')

# 2
add("02_hacker_typing.ps1", r'''
$w = New-Object -ComObject WScript.Shell
Start-Process notepad.exe; Start-Sleep -Seconds 1
$text = "ACCESO CONCEDIDO`nInfiltrando sistema...`nESTO ES SOLO UNA DEMO."
foreach ($c in $text.ToCharArray()) { $w.SendKeys($c); Start-Sleep -Milliseconds (Get-Random -Min 30 -Max 110) }
''')

# 3
add("03_fake_bsod.ps1", r'''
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
''')

# 4
add("04_fake_virus_found.ps1", r'''
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.MessageBox]::Show("Se detectaron 47 virus en tu sistema.`n(ES UNA BROMA, NO PASA NADA)","Windows Defender","OK","Warning")
''')

# 5
add("05_mouse_jitter.ps1", r'''
Add-Type -AssemblyName System.Windows.Forms
for ($i=0; $i -lt 40; $i++) {
    [System.Windows.Forms.Cursor]::Position = New-Object System.Drawing.Point((Get-Random -Min 100 -Max 900),(Get-Random -Min 100 -Max 700))
    Start-Sleep -Milliseconds 80
}
''')

# 6
add("06_volume_up.ps1", r'''
$w = New-Object -ComObject WScript.Shell
for ($i=0; $i -lt 10; $i++) { $w.SendKeys([char]175); Start-Sleep -Milliseconds 100 }
''')

# 7
add("07_volume_down.ps1", r'''
$w = New-Object -ComObject WScript.Shell
for ($i=0; $i -lt 10; $i++) { $w.SendKeys([char]174); Start-Sleep -Milliseconds 100 }
''')

# 8
add("08_caps_lock_spam.ps1", r'''
$w = New-Object -ComObject WScript.Shell
for ($i=0; $i -lt 6; $i++) { $w.SendKeys("{CAPSLOCK}"); Start-Sleep -Milliseconds 300 }
''')

# 9
add("09_open_calculator_spam.ps1", r'''
for ($i=0; $i -lt 5; $i++) { Start-Process calc.exe; Start-Sleep -Milliseconds 200 }
''')

# 10
add("10_fake_update_screen.ps1", r'''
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
''')

# 11
add("11_ascii_art_notepad.ps1", r'''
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
''')

# 12
add("12_fake_ransom_note.ps1", r'''
$w = New-Object -ComObject WScript.Shell
Start-Process notepad.exe; Start-Sleep -Seconds 1
$msg = "TUS ARCHIVOS HAN SIDO CIFRADOS (BROMA)`nEnvia 0 BTC a esta direccion: (no hay direccion)`nESTO ES SOLO UNA DEMO PARA EL CANAL."
foreach ($c in $msg.ToCharArray()) { $w.SendKeys($c); Start-Sleep -Milliseconds 20 }
''')

# 13
add("13_open_cat_videos.ps1", r'''
$urls = @(
  "https://www.youtube.com/watch?v=J---aiyznGQ",
  "https://www.youtube.com/watch?v=0Bmhjf0rKe8",
  "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
)
foreach ($u in $urls) { Start-Process $u; Start-Sleep -Milliseconds 400 }
''')

# 14
add("14_fake_low_battery.ps1", r'''
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.MessageBox]::Show("Bateria al 1%. Conecta el cargador ahora.`n(ES UNA BROMA)","Bateria","OK","Warning")
''')

# 15
add("15_type_slowly.ps1", r'''
$w = New-Object -ComObject WScript.Shell
Start-Process notepad.exe; Start-Sleep -Seconds 1
$phrase = "Hola... soy tu PC... y tengo algo que decirte... (demo)"
foreach ($c in $phrase.ToCharArray()) { $w.SendKeys($c); Start-Sleep -Milliseconds 250 }
''')

# 16
add("16_fake_crash_beep.ps1", r'''
for ($i=0; $i -lt 5; $i++) { [Console]::Beep(800,200); Start-Sleep -Milliseconds 100 }
''')

# 17
add("17_open_paint_smiley.ps1", r'''
Start-Process mspaint.exe
''')

# 18
add("18_fake_downloading.ps1", r'''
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
''')

# 19
add("19_shake_windows.ps1", r'''
Add-Type @"
using System; using System.Runtime.InteropServices;
public class W { [DllImport("user32.dll")] public static extern bool MoveWindow(IntPtr h,int x,int y,int w,int h2,bool r); }
"@
# just beep, harmless visual placeholder
[Console]::Beep(500,100)
''')

# 20
add("20_open_explorer_funny.ps1", r'''
Start-Process explorer.exe "C:\Windows\System32"
''')

# 21
add("21_fake_terminal_hack.ps1", r'''
$w = New-Object -ComObject WScript.Shell
Start-Process cmd.exe; Start-Sleep -Seconds 1
$cmds = @("echo [ACCESO CONCEDIDO]","echo Borrando sistema... (BROMA)","echo ESTO ES UNA DEMO")
foreach ($c in $cmds) { $w.SendKeys("$c{ENTER}"); Start-Sleep -Milliseconds 600 }
''')

# 22
add("22_open_10_tabs.ps1", r'''
for ($i=0; $i -lt 10; $i++) { Start-Process "https://www.youtube.com"; Start-Sleep -Milliseconds 200 }
''')

# 23
add("23_big_emoji.ps1", r'''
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
''')

# 24
add("24_fake_installing_malware.ps1", r'''
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.MessageBox]::Show("Instalando malware... 99%`n(BROMA, NO SE INSTALA NADA)","Instalador","OK","Information")
''')

# 25
add("25_beep_melody.ps1", r'''
$notes = @(262,294,330,349,392,440,494,523)
foreach ($n in $notes) { [Console]::Beep($n,150); Start-Sleep -Milliseconds 50 }
''')

# 26
add("26_open_notepad_many.ps1", r'''
for ($i=0; $i -lt 6; $i++) { Start-Process notepad.exe; Start-Sleep -Milliseconds 200 }
''')

# 27
add("27_fake_system_hacked.ps1", r'''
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
''')

# 28
add("28_open_youtube_search.ps1", r'''
Start-Process "https://www.youtube.com/results?search_query=meme+compilation"
''')

# 29
add("29_fake_error_dialog.ps1", r'''
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.MessageBox]::Show("Error 0x0000007B: El sistema se ha corrompido.`n(BROMA)","Error del sistema","OK","Error")
''')

# 30
add("30_clown_finale.ps1", r'''
# Combina varias bromas para un final de video
Start-Process "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
Start-Sleep -Seconds 2
[Console]::Beep(880,300)
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.MessageBox]::Show("Gracias por ver el canal!`nSuscribete y dale like.","CLOWN ESP32","OK","Information")
''')

count = 0
for name, content in SCRIPTS:
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    count += 1
print("Generated", count, "scripts in", OUT)
