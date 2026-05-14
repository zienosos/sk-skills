import os

base_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge"

print("Contents of product_knowledge directory:")
for item in os.listdir(base_dir):
    item_path = os.path.join(base_dir, item)
    print(f"  {item} (is_dir: {os.path.isdir(item_path)})")
    if os.path.isdir(item_path):
        print(f"    Contents:")
        for subitem in os.listdir(item_path):
            subitem_path = os.path.join(item_path, subitem)
            size = os.path.getsize(subitem_path) if os.path.isfile(subitem_path) else 0
            print(f"      {subitem} ({size} bytes)")
