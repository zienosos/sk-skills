import sys, os
sys.stdout.reconfigure(encoding='utf-8')
with open(r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\jiyou_rec1_raw.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()
meaningful = [l for l in lines if len(l.rstrip()) > 35]
print(f'Meaningful segments: {len(meaningful)}')
for i, l in enumerate(meaningful):
    print(f"{i:3d}: {l.rstrip()}")
