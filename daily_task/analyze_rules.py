import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

extract_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\attachments\extracted"
import os
xlsx_file = [f for f in os.listdir(extract_dir) if f.endswith('.xlsx')][0]
df = pd.read_excel(os.path.join(extract_dir, xlsx_file))

print(f"Total rows: {len(df)}")

# Check 配额规则 unique values
print("\n=== 配额规则 unique values ===")
quota_rules = df['配额规则'].dropna().unique()
for rule in quota_rules:
    count = len(df[df['配额规则'] == rule])
    print(f"{rule}: {count} rows")

# Filter for 港澳CC02组 + 港澳CC03组
print("\n=== Filter for 港澳CC02组 + 港澳CC03组 ===")
hk_groups = df[df['cc所属TL组别'].isin(['港澳CC02组', '港澳CC03组'])]
print(f"Hong Kong groups rows: {len(hk_groups)}")

# Check unique quota rules in HK groups
print("\n=== 配额规则 in HK groups ===")
hk_quota_rules = hk_groups['配额规则'].dropna().unique()
for rule in hk_quota_rules:
    count = len(hk_groups[hk_groups['配额规则'] == rule])
    print(f"{rule}: {count} rows")
