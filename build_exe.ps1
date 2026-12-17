$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$PythonExe = Join-Path $ProjectRoot ".venv\Scripts\python.exe"

if (-not (Test-Path $PythonExe)) {
    Write-Error "No se encontró el entorno virtual en .venv. Ejecuta primero: python -m venv .venv"
    exit 1
}

$RunningProc = Get-Process -Name "ProyectoDnd" -ErrorAction SilentlyContinue
if ($RunningProc) {
    Write-Error "ProyectoDnd.exe está abierto en este momento. Cierra la ventana de la app y vuelve a ejecutar .\build_exe.ps1."
    exit 1
}

Push-Location $ProjectRoot
try {
    & $PythonExe -c "from app.db import init_db; init_db(force_reseed=True)"
    if ($LASTEXITCODE -ne 0) {
        exit $LASTEXITCODE
    }

    & $PythonExe -m PyInstaller `
        --noconfirm `
        --clean `
        --onefile `
        --windowed `
        --name "ProyectoDnd" `
        --add-data "app\static;app\static" `
        --add-data "app\seed\spells_data.json;app\seed" `
        --add-data "data\proyectodnd.db;data" `
        --collect-all "webview" `
        --collect-all "pythonnet" `
        --collect-all "clr_loader" `
        --hidden-import "uvicorn.loops.asyncio" `
        --hidden-import "uvicorn.protocols.http.h11_impl" `
        --hidden-import "uvicorn.lifespan.on" `
        "launcher.py"

    if ($LASTEXITCODE -ne 0) {
        exit $LASTEXITCODE
    }

    Write-Host ""
    Write-Host "Ejecutable generado correctamente en:" -ForegroundColor Green
    Write-Host (Join-Path $ProjectRoot "dist\ProyectoDnd.exe")
}
finally {
    Pop-Location
}
