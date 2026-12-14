@echo off
cd /d "%~dp0"
echo Deteniendo servidor web en 127.0.0.1:8000...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr "127.0.0.1:8000" ^| findstr "LISTENING"') do taskkill /F /PID %%a >nul 2>&1
echo Deteniendo contenedor n8n sin borrar datos (docker compose stop)...
docker compose stop
echo Sistema detenido correctamente.
pause