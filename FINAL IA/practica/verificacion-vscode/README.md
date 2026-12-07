# Verificacion real de VS Code

Este arnes se ejecuta dentro del Extension Host de VS Code. Descubre `qwen3:4b-instruct` a traves de la extension oficial de Ollama y realiza una solicitud utilizando `vscode.lm`. No instala otra extension de usuario ni simula respuestas.

Antes de ejecutarlo: iniciar Ollama, descargar `qwen3:4b-instruct` e instalar `Ollama.ollama`.

Desde la raiz del proyecto, en PowerShell:

```powershell
$taskRoot = (Get-Location).Path
$taskCode = Join-Path $env:LOCALAPPDATA 'Programs\Microsoft VS Code\Code.exe'
Remove-Item Env:ELECTRON_RUN_AS_NODE -ErrorAction SilentlyContinue
& $taskCode --new-window --disable-workspace-trust --skip-welcome --skip-release-notes --user-data-dir "$taskRoot\tmp\vscode-test-user" --extensions-dir "$env:USERPROFILE\.vscode\extensions" --extensionDevelopmentPath="$taskRoot\practica\verificacion-vscode" --extensionTestsPath="$taskRoot\practica\verificacion-vscode\test.cjs" "$taskRoot"
```

La eliminacion de `ELECTRON_RUN_AS_NODE` afecta solo al proceso PowerShell actual y a sus hijos: permite iniciar la interfaz Electron de VS Code en lugar de tratar `Code.exe` como Node. No cambia variables persistentes del usuario o del sistema.

El resultado se guarda en `practica/evidencias/integracion-vscode.json`. Si ya existe, se conserva con otro nombre. `estado: correcto` requiere que el modelo seleccionado sea exactamente `qwen3:4b-instruct` del proveedor `ollama-models` y responda `LOCAL_OK`.

Esto comprueba el recorrido de la API de modelos del editor. La seleccion visual del modelo y el uso del panel Chat durante la exposicion se practican por separado.
