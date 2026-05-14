import sys
sys.stdout.reconfigure(encoding='utf-8')
content = open('daily_task/make_monthly_ppt_v4.py', encoding='utf-8').read()
old = 'AVATAR = "C:/Users/wangzengzeng/.openclaw/workspace-vipthink/avatar.jpg"'
new = 'AVATAR = "C:/Users/wangzengzeng/.openclaw/media/outbound/9e6b1449-a952-476a-8bec-40a1ee41ad86.jpg"'
content = content.replace(old, new)
open('daily_task/make_monthly_ppt_v4.py', 'w', encoding='utf-8').write(content)
print('Avatar updated')
