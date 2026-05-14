import sys
sys.stdout.reconfigure(encoding='utf-8')
from pptx import Presentation
desktop = r'C:\Users\wangzengzeng\Desktop'
SRC = desktop + '\\瑞瑞月度工作彙報_美化版.pptx'
TMP = desktop + '\\__tmp_del.pptx'
try:
    prs = Presentation(SRC)
    print('Slides:', len(prs.slides))
    # Show slides around 18-20
    for i in range(17, min(21, len(prs.slides))):
        s = prs.slides[i]
        t = [sh.text.strip() for sh in s.shapes if hasattr(sh,'text') and sh.text.strip()]
        title = t[0][:60] if t else ''
        print(f'  [{i+1}] {title}')
    # Delete slide 19 (index 18) - the duplicate
    rId = prs.slides._sldIdLst[18].rId
    prs.part.drop_rel(rId)
    del prs.slides._sldIdLst[18]
    print('Deleted slide 19')
    prs.save(TMP)
    print('Saved')
    import shutil
    shutil.copy2(TMP, SRC)
    print('Copied to SRC')
    # Verify
    p2 = Presentation(SRC)
    print('Slides after:', len(p2.slides))
    ok = True
    for i,s in enumerate(p2.slides):
        of = sum(1 for sh in s.shapes if hasattr(sh,'top') and hasattr(sh,'height') and (sh.top+sh.height)/914400>7.6)
        t = [sh.text.strip() for sh in s.shapes if hasattr(sh,'text') and sh.text.strip()]
        title = t[0][:50] if t else ''
        st = 'OK' if of==0 else 'OVF'
        if of>0: ok=False
        print(i+1,st,title)
    print('ALL OK!' if ok else 'HAS OVF!')
except Exception as e:
    print('Error:', e)
    import traceback
    traceback.print_exc()
