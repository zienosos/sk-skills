import sys
sys.stdout.reconfigure(encoding='utf-8')
with open(r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\jiyou_rec1_raw.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()
print(f'Total lines: {len(lines)}')
# Print ALL segments
out = []
for l in lines:
    txt = l.rstrip()
    if len(txt) > 20:
        out.append(txt)
print(f'Long segments: {len(out)}')
for x in out:
    print(x)
