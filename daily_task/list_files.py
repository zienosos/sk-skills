import os
import glob
import sys

extract_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\attachments\extracted"

files = glob.glob(os.path.join(extract_dir, "*"))
for f in files:
    name = os.path.basename(f)
    size = os.path.getsize(f)
    # Use ASCII-only output
    ascii_name = name.encode('ascii', 'replace').decode('ascii')
    print(f"{ascii_name}|{size}")
