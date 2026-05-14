import asyncio
import subprocess
import os

# First, let's try to launch Chrome in app mode directly
chrome_path = r"C:\Users\wangzengzeng\AppData\Local\Google\Chrome\Application\chrome.exe"

# Chrome flags to make it work better with automation
cmd = [
    chrome_path,
    "--no-first-run",
    "--no-default-browser-check",
    "--disable-extensions",
    "--disable-popup-blocking",
    "--disable-translate",
    "--app=https://bizcenter-h5-cms.61info.cn/#/",
    "--window-size=1280,720",
    "--new-window"
]

print(f"Launching Chrome with command: {' '.join(cmd)}")

# Launch as subprocess
process = subprocess.Popen(cmd)

print(f"Chrome launched with PID: {process.pid}")
print("Waiting for Chrome to stay open...")

# Wait for 5 minutes
try:
    process.wait(timeout=300)
except subprocess.TimeoutExpired:
    print("Time's up! Killing Chrome...")
    process.kill()
    
print("Done")
