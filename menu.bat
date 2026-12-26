@echo off
setlocal EnableDelayedExpansion
title CLOWN ESP32 - Menu de bromas

:menu
cls
echo ============================================================
echo   CLOWN ESP32 - Menu de scripts
echo   AVISO: Todos son bromas visuales inofensivas.
echo   No borran, no cifran y no roban datos.
echo ============================================================
echo.
set /a count=0
for %%F in ("%~dp0scripts\*.ps1") do (
  set /a count+=1
  set "script[!count!]=%%~nF"
)
for /l %%I in (1,1,!count!) do (
  echo   %%I. !script[%%I]!
)
echo.
echo   0. Salir
echo.
set "choice="
set /p "choice=Elige un numero (1-!count!): "
if "!choice!"=="0" goto :eof
if "!choice!"=="" goto :bad
set "sel="
for /l %%I in (1,1,!count!) do (
  if "!choice!"=="%%I" set "sel=!script[%%I]!"
)
if not defined sel goto :bad
echo.
echo Ejecutando: !sel!.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\!sel!.ps1"
echo.
echo Listo.
echo.
pause
goto :menu

:bad
echo.
echo Numero no valido.
echo.
pause
goto :menu
