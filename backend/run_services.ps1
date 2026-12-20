# One-click runner: starts backend and frontend, writes logs, and tails them with prefixes.
# Usage:
#   powershell -ExecutionPolicy Bypass -File .\run_services.ps1
# Press Ctrl+C to stop tailing; services will keep running.

$root = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $root

$logs = Join-Path $root 'logs'
New-Item -ItemType Directory -Path $logs -Force | Out-Null

$backendLog = Join-Path $logs 'backend.log'
$backendErr = Join-Path $logs 'backend.err.log'
$frontendLog = Join-Path $logs 'frontend.log'
$frontendErr = Join-Path $logs 'frontend.err.log'

Write-Host "Starting backend and frontend; logs -> $logs"

# Start backend using Start-Process with redirected output
Start-Process -FilePath 'python' -ArgumentList '-m','uvicorn','main:app','--host','0.0.0.0','--port','8000' -WorkingDirectory $root -WindowStyle Hidden -RedirectStandardOutput $backendLog -RedirectStandardError $backendErr

# Start frontend (Streamlit) with redirected output
Start-Process -FilePath 'streamlit' -ArgumentList 'run','dashboard.py','--server.address','0.0.0.0','--server.port','8501' -WorkingDirectory $root -WindowStyle Hidden -RedirectStandardOutput $frontendLog -RedirectStandardError $frontendErr

Start-Sleep -Seconds 1

# Start tail jobs that prefix lines; their outputs are collected and streamed below
Start-Job -Name backendTail -ScriptBlock { param($p) Get-Content -Path $p -Tail 0 -Wait | ForEach-Object { Write-Output "BACKEND: $_" } } -ArgumentList $backendLog
Start-Job -Name frontendTail -ScriptBlock { param($p) Get-Content -Path $p -Tail 0 -Wait | ForEach-Object { Write-Output "FRONTEND: $_" } } -ArgumentList $frontendLog

Write-Host "Tailing logs. Press Ctrl+C to stop tailing (processes keep running)."

try {
    while ($true) {
        Receive-Job -Name backendTail -Keep | ForEach-Object { Write-Host $_ }
        Receive-Job -Name frontendTail -Keep | ForEach-Object { Write-Host $_ }
        Start-Sleep -Milliseconds 200
    }
} catch [System.Exception] {
    Write-Host "Stopping tails..."
    Stop-Job -Name backendTail -Force -ErrorAction SilentlyContinue
    Stop-Job -Name frontendTail -Force -ErrorAction SilentlyContinue
    Remove-Job -Name backendTail,frontendTail -Force -ErrorAction SilentlyContinue
}

Write-Host "Done. Backend and frontend are still running in background processes."
