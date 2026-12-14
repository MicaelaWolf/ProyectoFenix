$ErrorActionPreference = "Stop"
$ProjectDir = if ($PSScriptRoot) { $PSScriptRoot } else { "D:\OneDrive\Documentos\GitHub\ProyectoFenix" }
Set-Location $ProjectDir

Write-Host "=== 1. Verificando configuracion local ===" -ForegroundColor Cyan
if (-not (Test-Path "$ProjectDir\config.json") -and (Test-Path "$ProjectDir\config.example.json")) {
    $raw = [System.IO.File]::ReadAllText("$ProjectDir\config.example.json")
    [System.IO.File]::WriteAllText("$ProjectDir\config.json", $raw, (New-Object System.Text.UTF8Encoding($false)))
    Write-Host "config.json creado en UTF-8 sin BOM." -ForegroundColor Green
}

Write-Host "`n=== 2. Verificando Docker Desktop ===" -ForegroundColor Cyan
$dockerReady = $false
try {
    docker info *> $null
    if ($LASTEXITCODE -eq 0) { $dockerReady = $true }
} catch {}

if (-not $dockerReady) {
    $dockerExe = "C:\Program Files\Docker\Docker\Docker Desktop.exe"
    if (Test-Path $dockerExe) {
        Write-Host "Abriendo Docker Desktop..." -ForegroundColor Yellow
        Start-Process $dockerExe
    } else {
        Write-Error "No se encontro Docker Desktop en $dockerExe"
        exit 1
    }

    Write-Host "Esperando a que el motor de Docker pase a Engine running..." -ForegroundColor Yellow
    $intentos = 0
    while (-not $dockerReady -and $intentos -lt 60) {
        Start-Sleep -Seconds 3
        $intentos++
        try {
            docker info *> $null
            if ($LASTEXITCODE -eq 0) { $dockerReady = $true }
        } catch {}
    }

    if (-not $dockerReady) {
        Write-Error "Docker Desktop no respondio a tiempo. Revisa la ventana de Docker Desktop."
        exit 1
    }
}
Write-Host "Docker Engine activo." -ForegroundColor Green

Write-Host "`n=== 3. Levantando n8n en Docker ===" -ForegroundColor Cyan
docker compose up -d --wait
docker compose ps

Write-Host "`n=== 4. Habilitando servidor web local ===" -ForegroundColor Cyan
$webRunning = Get-NetTCPConnection -LocalAddress 127.0.0.1 -LocalPort 8000 -State Listen -ErrorAction SilentlyContinue
if (-not $webRunning) {
    Start-Process python -ArgumentList "-m", "app.web_server" -WorkingDirectory $ProjectDir -WindowStyle Minimized
    Start-Sleep -Seconds 2
    Write-Host "Servidor web iniciado en http://127.0.0.1:8000 (ventana minimizada)." -ForegroundColor Green
} else {
    Write-Host "El servidor web ya estaba activo en http://127.0.0.1:8000." -ForegroundColor Green
}

Write-Host "`n=== 5. Abriendo n8n e interfaz web ===" -ForegroundColor Cyan
Start-Process "http://127.0.0.1:5678"
Start-Process "http://127.0.0.1:8000"

Write-Host "`nTodo listo:" -ForegroundColor Green
Write-Host " - n8n:          http://127.0.0.1:5678"
Write-Host " - Interfaz web: http://127.0.0.1:8000"
Write-Host " - Lote inbox/:  python -m app.processor"