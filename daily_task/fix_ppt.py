# -*- coding: utf-8 -*-
content = open('daily_task/make_clawx_ppt_v2.py', encoding='utf-8').read()
import re
# Fix the T function signature
old = 'def T(sl, text, x, y, w, h, sz=12, bold=False, color=TDARK,\n      align=PP_ALIGN.LEFT, italic=False, font="Arial"):'
new = 'def T(sl, text, x, y, w, h, sz=12, bold=False, color=TDARK,\n      align=PP_ALIGN.LEFT, italic=False, font="Arial", vl=False):'
content = content.replace(old, new)
# Remove valign=None from calls
content = re.sub(r',\s*valign=None', '', content)
open('daily_task/make_clawx_ppt_v2.py', 'w', encoding='utf-8').write(content)
print('Fixed. Lines:', content.count('\n'))
