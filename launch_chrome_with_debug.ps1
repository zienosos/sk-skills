$chromePath = "C:\Users\wangzengzeng\AppData\Local\Google\Chrome\Application\chrome.exe"
$userDataDir = "C:\Users\wangzengzeng\AppData\Local\Google\Chrome\User Data"

Start-Process -FilePath $chromePath -ArgumentList "--remote-debugging-port=9222", "--user-data-dir=`"$userDataDir`"" -WindowStyle Normal

Write-Host "Chrome should be launching with debugging port 9222..."
Write-Host "Please scan the QR code and login, then tell me."
