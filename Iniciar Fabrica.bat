@echo off
chcp 65001 >nul
title Fabrica de Videos
cd /d "%~dp0"
if not exist node_modules (
  echo  Primero ejecuta Instalar.bat
  pause
  exit /b 1
)
if not exist dist\index.html call npm run build
echo.
echo  Fabrica de Videos en marcha. Deja esta ventana abierta mientras produces videos.
echo  El panel se abre en tu navegador: http://localhost:4545
echo.
call npx tsx server/index.ts
pause
