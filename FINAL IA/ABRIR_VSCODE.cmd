@echo off
setlocal
set ELECTRON_RUN_AS_NODE=
cd /d "%~dp0"
if exist "%~dp0tmp\vscode-portable\Code.exe" (
    start "" "%~dp0tmp\vscode-portable\Code.exe" --new-window --user-data-dir "%~dp0tmp\vscode-test-user" --extensions-dir "%~dp0tmp\vscode-test-extensions" "%~dp0"
) else (
    start "" "%LOCALAPPDATA%\Programs\Microsoft VS Code\Code.exe" --new-window "%~dp0"
)
endlocal
