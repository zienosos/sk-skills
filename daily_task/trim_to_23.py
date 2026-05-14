import sys, shutil
sys.stdout.reconfigure(encoding='utf-8')
from pptx import Presentation
desktop = r'C:\Users\wangzengzeng\Desktop'
SRC = desktop + '\\瑞瑞月度彙報_美化版.pptx'
OUT = desktop + '\\瑞瑞月度工作彙報_美化版.pptx'
TMP = desktop + '\\__trim23.pptx'
prs = Presentation(SRC)
print('Before:', len(prs.slides), 'slides')
# Delete slides 24-28 (indices 23-27, 5 slides from the end)
sldIdLst = prs.slides._sldIdLst
for i in range(5):
    idx = len(sldIdLst) - 1  # always last
    rId = sldIdLst[idx].rId
    prs.part.drop_rel(rId)
    del sldIdLst[idx]
    print(f'  Deleted slide at index {idx}')
print('After:', len(prs.slides), 'slides')
prs.save(TMP)
print('Saved to TMP')
import os
print('TMP size:', os.path.getsize(TMP))
shutil.copy2(TMP, OUT)
print('Copied to OUT')
# Verify
p2 = Presentation(OUT)
print('\nFinal slides:', len(p2.slides))
ok = True
for i, s in enumerate(p2.slides):
    of = sum(1 for sh in s.shapes if hasattr(sh,'top') and hasattr(sh,'height') and (sh.top+sh.height)/914400 > 7.6)
    t = [sh.text.strip() for sh in s.shapes if hasattr(sh,'text') and sh.text.strip()]
    title = t[0][:55] if t else ''
    st = 'OK' if of == 0 else 'OVF'
    if of > 0: ok = False
    print(f'{i+1:2d}. {st}  {title}')
print()
print('ALL OK!' if ok else 'HAS OVF!')
