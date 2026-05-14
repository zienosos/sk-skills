import os
import glob

base_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge"

# Find all PNG files
png_files = []
for root, dirs, files in os.walk(base_dir):
    for file in files:
        if file.endswith('.png'):
            full_path = os.path.join(root, file)
            png_files.append(full_path)
            print(f"Found: {full_path}")

print(f"\nTotal PNG files: {len(png_files)}")

# Save file list for later use
with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\png_files.txt", "w", encoding="utf-8") as f:
    for png_file in png_files:
        f.write(png_file + "\n")
