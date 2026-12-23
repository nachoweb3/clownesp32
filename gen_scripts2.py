# -*- coding: utf-8 -*-
import os
OUT = "scripts"
os.makedirs(OUT, exist_ok=True)

SCRIPTS = []
def add(name, content):
    SCRIPTS.append((name, content))

add("31_open_spotify.ps1", r'''
Start-Process "https://open.spotify.com"
''')

add("32_fake_blue_screen_text.ps1", r'''
$w = New-Object -ComObject WScript.Shell
Start-Process notepad.exe; Start-Sleep -Seconds 1
$msg = "BLUE SCREEN OF DEATH (BROMA)`nStop code: CLOWN_ESP32_DEMO`nESTO ES SOLO UNA DEMO."
foreach ($c in $msg.ToCharArray()) { $w.SendKeys($c); Start-Sleep -Milliseconds 20 }
''')

add("33_open_discord.ps1", r'''
Start-Process "https://discord.com"
''')

add("34_fake_windows_defender_scan.ps1", r'''
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.MessageBox]::Show("Escaneo completado: 0 amenazas.`n(BROMA)","Windows Defender","OK","Information")
''')

add("35_open_calculator_and_type.ps1", r'''
Start-Process calc.exe
Start-Sleep -Seconds 1
$w = New-Object -ComObject WScript.Shell
$w.SendKeys("123456789")
''')

add("36_fake_disk_full.ps1", r'''
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.MessageBox]::Show("Disco C: lleno. Libera espacio.`n(BROMA)","Espacio en disco","OK","Warning")
''')

add("37_open_youtube_music.ps1", r'''
Start-Process "https://music.youtube.com"
''')

add("38_type_password_fake.ps1", r'''
$w = New-Object -ComObject WScript.Shell
Start-Process notepad.exe; Start-Sleep -Seconds 1
$w.SendKeys("hunter2")
''')

add("39_fake_network_error.ps1", r'''
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.MessageBox]::Show("Sin conexion a internet.`n(BROMA)","Red","OK","Error")
''')

add("40_open_snipping_tool.ps1", r'''
Start-Process "snippingtool.exe"
''')

add("41_beep_alarm.ps1", r'''
for ($i=0; $i -lt 8; $i++) { [Console]::Beep(1000,100); Start-Sleep -Milliseconds 100 }
''')

add("42_fake_printer_error.ps1", r'''
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.MessageBox]::Show("Impresora sin papel.`n(BROMA)","Impresora","OK","Warning")
''')

add("43_open_task_manager.ps1", r'''
Start-Process "taskmgr.exe"
''')

add("44_type_lorem.ps1", r'''
$w = New-Object -ComObject WScript.Shell
Start-Process notepad.exe; Start-Sleep -Seconds 1
$lorem = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. (DEMO)"
foreach ($c in $lorem.ToCharArray()) { $w.SendKeys($c); Start-Sleep -Milliseconds 40 }
''')

add("45_fake_activation.ps1", r'''
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.MessageBox]::Show("Windows no esta activado.`n(BROMA)","Activacion","OK","Warning")
''')

add("46_open_paint_and_draw.ps1", r'''
Start-Process mspaint.exe
''')

add("47_fake_update_available.ps1", r'''
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.MessageBox]::Show("Hay una actualizacion disponible.`n(BROMA)","Windows Update","OK","Information")
''')

add("48_open_cmd_and_echo.ps1", r'''
Start-Process cmd.exe
Start-Sleep -Seconds 1
$w = New-Object -ComObject WScript.Shell
$w.SendKeys("echo Hola desde CLOWN ESP32{ENTER}")
''')

add("49_fake_battery_charging.ps1", r'''
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.MessageBox]::Show("Bateria cargando... (BROMA)","Bateria","OK","Information")
''')

add("50_clown_gracias.ps1", r'''
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.MessageBox]::Show("Gracias por ver CLOWN ESP32!`nSuscribete y dale like.","CLOWN ESP32","OK","Information")
''')

count = 0
for name, content in SCRIPTS:
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    count += 1
print("Generated", count, "scripts in", OUT)
