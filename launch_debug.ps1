$chromePath = "C:\Users\wangzengzeng\AppData\Local\Google\Chrome\Application\chrome.exe"
$debugPort = 9222

# Launch Chrome with debugging enabled
$process = Start-Process -FilePath $chromePath -ArgumentList "--remote-debugging-port=$debugPort","--user-data-dir=`"C:\Users\wangzengzeng\AppData\Local\Google\Chrome\User Data`"" -PassThru -WindowStyle Normal

Write-Host "Chrome started with PID: $($process.Id)"
Write-Host "Waiting for Chrome to be ready..."
Start-Sleep -Seconds 5

# Check if port is listening
$listening = Get-NetTCPConnection -LocalPort $debugPort -ErrorAction SilentlyContinue
if ($listening) {
    Write-Host "SUCCESS! Debug port $debugPort is listening!"
} else {
    Write-Host "WARNING: Port $debugPort is not listening yet"
}
