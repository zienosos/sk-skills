import pandas as pd
import os
import sys

# Set output encoding
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# 找到Excel文件
extract_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\attachments\extracted"
files = os.listdir(extract_dir)
xlsx_file = [f for f in files if f.endswith('.xlsx')][0]
xlsx_path = os.path.join(extract_dir, xlsx_file)

print(f"Reading file...")

# 读取Excel
df = pd.read_excel(xlsx_path)

print(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns")
print(f"Columns: {df.columns.tolist()}")

# Check for group columns
print("\n=== Checking for group/team columns ===")
for col in df.columns:
    col_lower = col.lower()
    if any(keyword in col_lower for keyword in ['group', 'team', 'group', 'cc', '组', '团队']):
        print(f"Found: {col}")
        print(f"  Unique values sample: {df[col].dropna().unique()[:10]}")
