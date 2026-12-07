@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Hands On 8 - Qwen 3 local
echo Integrantes: Johan Moises Cardona Rosales y Estiben Yair Lopez Leveron
echo.
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0practica\preparar.ps1"
if errorlevel 1 goto fallo
python "%~dp0practica\demo.py" --diagnostico
if errorlevel 1 goto fallo
echo.
echo Se pedira a Qwen 3 una funcion de suma y se comprobara su respuesta.
python "%~dp0practica\demo.py" --verificar-suma
if errorlevel 1 goto fallo
echo.
echo Demostracion terminada correctamente.
echo Para el chat: abre esta carpeta en VS Code y elige Ollama / qwen3:4b-instruct.
pause
exit /b 0
:fallo
echo.
echo La demostracion no termino. Consulta README.md y practica\GUIA_EXAMEN.md.
pause
exit /b 1
