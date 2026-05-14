import os, glob
session_dir = r'C:\Users\wangzengzeng\.openclaw\agents\vipthink\sessions'
files = sorted(glob.glob(os.path.join(session_dir, '*.jsonl')), key=os.path.getmtime, reverse=True)
for f in files[:10]:
    import datetime
    mtime = datetime.datetime.fromtimestamp(os.path.getmtime(f))
    print(f'{mtime} | {os.path.basename(f)}')
