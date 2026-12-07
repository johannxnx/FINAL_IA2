[CmdletBinding()]
param([switch]$DescargarModelo, [switch]$CompatibilidadCuda = $true, [switch]$SoloCPU)

$ErrorActionPreference = 'Stop'
$taskOllamaPath = Join-Path $env:LOCALAPPDATA 'Programs\Ollama\ollama.exe'
$taskCommand = Get-Command ollama -ErrorAction SilentlyContinue
if ($taskCommand) { $taskOllamaPath = $taskCommand.Source }
if (-not (Test-Path -LiteralPath $taskOllamaPath)) {
    throw 'Instala Ollama desde https://ollama.com/download/windows y vuelve a ejecutar este archivo. Alternativa: winget install --id Ollama.Ollama --exact'
}

$env:OLLAMA_HOST = '127.0.0.1:11434'
$env:OLLAMA_NO_CLOUD = '1'
$env:OLLAMA_CONTEXT_LENGTH = '4096'
if ($CompatibilidadCuda) {
    $env:OLLAMA_LLM_LIBRARY = 'cuda_v12'
    $env:GGML_CUDA_DISABLE_GRAPHS = '1'
}
if ($SoloCPU) { $env:CUDA_VISIBLE_DEVICES = '-1'; $env:OLLAMA_VULKAN = '0' }
$env:Path = (Split-Path -Parent $taskOllamaPath) + ';' + $env:Path
$taskEvidencePath = Join-Path $PSScriptRoot 'evidencias'
New-Item -ItemType Directory -Path $taskEvidencePath -Force | Out-Null

try {
    $taskVersion = Invoke-RestMethod -Uri 'http://127.0.0.1:11434/api/version' -TimeoutSec 3
} catch {
    $taskStamp = Get-Date -Format 'yyyyMMdd-HHmmss'
    $taskServer = Start-Process -FilePath $taskOllamaPath -ArgumentList 'serve' -WindowStyle Hidden -PassThru -RedirectStandardOutput (Join-Path $taskEvidencePath "servidor-$taskStamp.stdout.log") -RedirectStandardError (Join-Path $taskEvidencePath "servidor-$taskStamp.stderr.log")
    $taskVersion = $null
    for ($taskAttempt = 0; $taskAttempt -lt 20; $taskAttempt++) {
        Start-Sleep -Milliseconds 500
        try {
            $taskVersion = Invoke-RestMethod -Uri 'http://127.0.0.1:11434/api/version' -TimeoutSec 2
            break
        } catch { }
    }
    if (-not $taskVersion) { throw 'Ollama no inicio. Consulta los logs en practica/evidencias.' }
    Write-Output "Servidor iniciado con PID $($taskServer.Id), nube deshabilitada para este proceso."
}

Write-Output "Ollama: $($taskVersion.version) | API: http://127.0.0.1:11434"
if ($DescargarModelo) {
    & $taskOllamaPath pull qwen3:4b-instruct
    if ($LASTEXITCODE -ne 0) { throw 'La descarga de qwen3:4b-instruct no termino correctamente.' }
}
& $taskOllamaPath list
if ($LASTEXITCODE -ne 0) { throw 'No se pudo consultar la lista de modelos.' }
Write-Output 'Diagnostico: python practica/demo.py --diagnostico'
Write-Output 'Demostracion: python practica/demo.py --verificar-suma'
Write-Output 'Si el servidor ya estaba abierto, conserva su configuracion anterior. El cliente de esta practica usa exclusivamente el modelo local qwen3:4b-instruct.'
