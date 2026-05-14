import sys, os
sys.stdout.reconfigure(encoding='utf-8')

with open(r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\jiyou_rec1_raw.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Write meaningful segments to a new file
out_lines = []
for l in lines:
    txt = l.strip()
    if len(txt) > 25:
        out_lines.append(txt)

out_path = r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\jiyou_rec1_clean.txt'
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(f'Total segments: {len(lines)}, Meaningful: {len(out_lines)}\n\n')
    for x in out_lines:
        f.write(x + '\n')

print(f'Written {len(out_lines)} meaningful segments', flush=True)
