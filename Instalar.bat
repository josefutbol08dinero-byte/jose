@echo off
chcp 65001 >nul
title Instalar Fabrica de Videos
cd /d "%~dp0"
echo.
echo  === Instalando la Fabrica de Videos ===
echo.
where node >nul 2>nul
if errorlevel 1 (
  echo  Falta Node.js. Se abrira la pagina de descarga: instala la version LTS
  echo  y luego vuelve a ejecutar este archivo.
  start https://nodejs.org/es/download
  pause
  exit /b 1
)
echo  [1/4] Instalando dependencias (puede tardar unos minutos)...
call npm install --no-audit --no-fund
if errorlevel 1 goto error
echo  [2/4] Descargando el navegador que renderiza los videos...
call npx remotion browser ensure
if errorlevel 1 goto error
echo  [3/4] Preparando el panel...
call npm run build
if errorlevel 1 goto error
echo  [4/4] Creando acceso directo en el escritorio...
powershell -NoProfile -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut([Environment]::GetFolderPath('Desktop')+'\Fabrica de Videos.lnk');$s.TargetPath='%~dp0Iniciar Fabrica.bat';$s.WorkingDirectory='%~dp0';$s.IconLocation='shell32.dll,115';$s.Save()"
echo.
echo  Listo. Abre la fabrica con el acceso directo "Fabrica de Videos" del escritorio.
echo.
pause
exit /b 0
:error
echo.
echo  Algo fallo durante la instalacion. Revisa el mensaje de arriba.
pause
exit /b 1
