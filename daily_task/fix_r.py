#!/usr/bin/env python3
f = open(r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\build_p1.py', 'r', encoding='utf-8')
content = f.read()
f.close()
# Rename function R to RECT to avoid collision with R=RGBColor red
content = content.replace('def R(sh,l,t,w,h,fi=None,li=None):\n    s=sh.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))\n    if fi: s.fill.solid(); s.fill.fore_color.rgb=fi\n    else: s.fill.background()\n    if li: s.line.color.rgb=li; s.line.width=Pt(1)\n    else: s.line.fill.background()', 
    'def RECT(sh,l,t,w,h,fi=None,li=None):\n    s=sh.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))\n    if fi: s.fill.solid(); s.fill.fore_color.rgb=fi\n    else: s.fill.background()\n    if li: s.line.color.rgb=li; s.line.width=Pt(1)\n    else: s.line.fill.background()')
# Also rename all calls to R() to RECT()
content = content.replace('R(s,', 'RECT(s,')
# Fix skills list - R is now RD (red color)
content = content.replace("('sales-faq','\xe9\x8a\xb7\xe5\x94\xaeFAQ','5\xe5\x80\x8b\xe5\xaf\xa6\xe6\x88\xb0\xe6\xa1\x88\xe4\xbe\x8b \xc2\xb7 \xe6\xb1\xba\xe7\xad\x96\xe4\xba\xba\xe8\x99\x95\xe7\x90\x86',RD),", 
    "('sales-faq','\xe9\x8a\xb7\xe5\x94\xaeFAQ','5\xe5\x80\x8b\xe5\xaf\xa6\xe6\x88\xb0\xe6\xa1\x88\xe4\xbe\x8b \xc2\xb7 \xe6\xb1\xba\xe7\xad\x96\xe4\xba\xba\xe8\x99\x95\xe7\x90\x86',R),")
f = open(r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\build_p1.py', 'w', encoding='utf-8')
f.write(content)
f.close()
print('Done')
