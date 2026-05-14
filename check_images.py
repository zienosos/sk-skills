from PIL import Image
import os

base_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\产品知识"

for i in range(1, 5):
    filename = f"海外益智產品介紹0121(1)_0{i}.png"
    filepath = os.path.join(base_dir, filename)
    
    if os.path.exists(filepath):
        try:
            with Image.open(filepath) as img:
                print(f"\n{filename}:")
                print(f"  Size: {img.size}")
                print(f"  Mode: {img.mode}")
                print(f"  Format: {img.format}")
                print(f"  File size: {os.path.getsize(filepath) / 1024 / 1024:.2f} MB")
        except Exception as e:
            print(f"Error reading {filename}: {e}")
