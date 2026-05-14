import rarfile
import os

rar_path = r"C:\Users\wangzengzeng\.openclaw\media\outbound\5a026def-6dda-42b6-a560-9d6fd4f3fb43.rar"
extract_to = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge"

try:
    with rarfile.RarFile(rar_path) as rf:
        rf.extractall(extract_to)
    print("Extraction successful")
except Exception as e:
    print(f"Error: {e}")
