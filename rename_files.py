import os

base_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge"

# Rename directory
old_dir = os.path.join(base_dir, "��Ʒ֪ʶ")
new_dir = os.path.join(base_dir, "产品知识")
if os.path.exists(old_dir):
    os.rename(old_dir, new_dir)
    print(f"Renamed directory to: 产品知识")

# Rename files
files = [
    ("�������ǮaƷ��B0121(1)_01.png", "海外益智產品介紹0121(1)_01.png"),
    ("�������ǮaƷ��B0121(1)_02.png", "海外益智產品介紹0121(1)_02.png"),
    ("�������ǮaƷ��B0121(1)_03.png", "海外益智產品介紹0121(1)_03.png"),
    ("�������ǮaƷ��B0121(1)_04.png", "海外益智產品介紹0121(1)_04.png"),
]

for old_name, new_name in files:
    old_path = os.path.join(new_dir, old_name)
    new_path = os.path.join(new_dir, new_name)
    if os.path.exists(old_path):
        os.rename(old_path, new_path)
        print(f"Renamed: {old_name} -> {new_name}")

print("\nAll files:")
for f in os.listdir(new_dir):
    print(f"  - {f}")
