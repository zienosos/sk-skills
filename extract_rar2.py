import rarfile
import os

rar_path = r"C:\Users\wangzengzeng\.openclaw\media\outbound\5a026def-6dda-42b6-a560-9d6fd4f3fb43.rar"
extract_to = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge"

# Try to use unrar from WinRAR if available
rarfile.UNRAR_TOOL = r"C:\Program Files\WinRAR\UnRAR.exe"

try:
    with rarfile.RarFile(rar_path) as rf:
        print("Files in archive:")
        for f in rf.namelist():
            print(f"  - {f}")
        rf.extractall(extract_to)
    print("Extraction successful")
except Exception as e:
    print(f"Error: {e}")
    # Try alternative tool
    try:
        rarfile.UNRAR_TOOL = r"C:\Program Files (x86)\WinRAR\UnRAR.exe"
        with rarfile.RarFile(rar_path) as rf:
            rf.extractall(extract_to)
        print("Extraction successful with alternative path")
    except Exception as e2:
        print(f"Alternative also failed: {e2}")
