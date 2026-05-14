# Check Chrome processes and try CDP
$ErrorActionPreference = "SilentlyContinue"

Write-Output "=== Chrome Processes ==="
Get-Process chrome | Select Id, MainWindowTitle, StartTime | Format-Table

Write-Output ""
Write-Output "=== CDP Ports ==="
foreach ($port in @(18999, 9222, 9223, 9224, 9333)) {
    try {
        $resp = Invoke-WebRequest -Uri "http://localhost:$port/json/version" -TimeoutSec 1 -ErrorAction Stop
        Write-Output "Port $port : $($resp.Content)"
    } catch {
        Write-Output "Port $port : not available"
    }
}
