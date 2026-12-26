# CLOWN ESP32 - Demo Collection

Coleccion de scripts de demostracion para canal de ciberseguridad.
Todos los scripts son **inofensivos y solo visuales**. No cifran, no borran ni exfiltran nada.

## Contenido
- `menu.bat` - menu con numeros para lanzar cualquiera de los 50 scripts.
- `scripts/` - 50 scripts PowerShell para Windows (bromas visuales).
- `macros/` - macros USB HID para el USB Lab del ELITEOS ESP32 NINJA.

## Uso de los scripts PowerShell
Opcion rapida: doble clic en `menu.bat` y elige un numero (1-50).
El menu muestra un aviso de que son bromas visuales inofensivas.

Tambien puedes ejecutar un script directo:
```
powershell -ExecutionPolicy Bypass -File scripts\01_rickroll_tabs.ps1
```

## Uso de las macros USB Lab
1. Conecta el ESP32 y entra a `http://192.168.4.1/`.
2. Abre USB Lab y sube el archivo `.ecs`.
3. Arma la macro y confirma con una pulsacion corta de BOOT.
4. El ESP32 escribe el texto en la ventana activa del PC.

## Nota sobre auto-ejecucion
El ESP32 no auto-ejecuta al conectarse. El USB Lab requiere armar la macro desde la web y confirmar con BOOT. Esto evita que se dispare en equipos ajenos sin consentimiento. Si quieres una demo "plug and play", hazlo solo en tu propio equipo de pruebas.
