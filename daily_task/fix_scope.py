#!/usr/bin/env python3
f = open(r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\build_p2.py', 'r', encoding='utf-8').read()
# Fix cont() to return s
old = 'def cont(title,sub=None):\n    s=ns(); RECT(s,0,0,13.33,7.5,fi=C_W)\n    RECT(s,0,0,13.33,0.08,fi=C_N)\n    T(s,title,0.5,0.2,12.5,0.7,sz=22,b=True,c=C_N)\n    if sub: T(s,sub,0.5,0.72,12.5,0.35,sz=11,c=C_Gr)\n\n# SLIDE 6: cc-register'
new = 'def cont(title,sub=None):\n    s=ns(); RECT(s,0,0,13.33,7.5,fi=C_W)\n    RECT(s,0,0,13.33,0.08,fi=C_N)\n    T(s,title,0.5,0.2,12.5,0.7,sz=22,b=True,c=C_N)\n    if sub: T(s,sub,0.5,0.72,12.5,0.35,sz=11,c=C_Gr)\n    return s\n\n# SLIDE 6: cc-register'
if old in f:
    f = f.replace(old, new)
    print('Fixed cont() to return s')
else:
    print('ERROR: cont() pattern not found')
    print('Looking for:', repr(old[:80]))

# Update cont() calls to capture return value
replacements = [
    ("cont('cc-register", "s=cont('cc-register"),
    ("cont('daily-report", "s=cont('daily-report"),
    ("cont('tongshi-tongci", "s=cont('tongshi-tongci"),
    ("cont('核心認知①", "s=cont('核心認知①"),
    ("cont('核心認知②", "s=cont('核心認知②"),
    ("cont('核心認知③", "s=cont('核心認知③"),
]
count = 0
for old, new in replacements:
    if old in f:
        f = f.replace(old, new)
        count += 1
        print(f'Replaced: {old[:40]}')

print(f'Total replacements: {count}')
open(r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\build_p2.py', 'w', encoding='utf-8').write(f)
