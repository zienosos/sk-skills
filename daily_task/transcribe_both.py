import subprocess
import sys
import os

# Check available tools
try:
    result = subprocess.run(['uv', 'run', 'pip', 'show', 'openai-whisper'], 
                          capture_output=True, text=True, timeout=30)
    print("Whisper check:", result.stdout[:200] if result.stdout else result.stderr[:200])
except Exception as e:
    print(f"Error: {e}")

# Check ffmpeg
result2 = subprocess.run(['ffmpeg', '-version'], capture_output=True, text=True, timeout=10)
print("FFmpeg:", result2.stdout[:100] if result2.stdout else "not found")
