import zipfile, re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
SRC = os.path.join(desktop, '瑞瑞月度工作彙報_美化版.pptx')
TMP = os.path.join(desktop, '__slides_fixed.pptx')
with zipfile.ZipFile(SRC) as z:
    data = {n: z.read(n) for n in z.namelist()}
def fix_slide_overflow(slide_xml):
    # Find shapes with cy > 6858000 (7.5 inches) and reduce them
    # Also find shapes with y + cy > 6858000 and reduce cy
    changes = []
    # Pattern: <a:ext cx="..." cy="..."/>
    def fix_ext(m):
        cx = int(m.group(1))
        cy = int(m.group(2))
        if cy > 6858000:
            changes.append(f'cy {cy}->{6858000}')
            return f'cx="{cx}" cy="{6858000}"'
        return m.group(0)
    new_xml = re.sub(r'cx="(\d+)" cy="(\d+)"', fix_ext, slide_xml)
    return new_xml, changes
# Fix slides 12, 13, 22, 23 (indices 11, 12, 21, 22)
slides_to_fix = {
    'slide12.xml': '02案例①',
    'slide13.xml': '02案例②-⑤',
    'slide22.xml': '03詳細內容',
    'slide23.xml': '03總結'
}
for sn, name in slides_to_fix.items():
    path = f'ppt/slides/{sn}'
    if path in data:
        content = data[path].decode('utf-8')
        new_content, changes = fix_slide_overflow(content)
        data[path] = new_content.encode('utf-8')
        print(f'{sn} ({name}): {changes[:3]}')
    else:
        print(f'{sn} NOT FOUND')
# Write
with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, c in data.items():
        z.writestr(n, c)
print('Written:', os.path.getsize(TMP))
shutil.copy2(TMP, SRC)
print('Copied to SRC')
# Verify
from pptx import Presentation
p = Presentation(SRC)
print('\nFinal:', len(p.slides), 'slides')
ok = True
for i, s in enumerate(p.slides):
    of = sum(1 for sh in s.shapes if hasattr(sh,'top') and hasattr(sh,'height') and (sh.top+sh.height)/914400 > 7.6)
    t = [sh.text.strip() for sh in s.shapes if hasattr(sh,'text') and sh.text.strip()]
    title = t[0][:55] if t else ''
    st = 'OK' if of == 0 else f'OVF({of})'
    if of > 0: ok = False
    print(f'{i+1:2d}. {st}  {title}')
print()
print('ALL OK!' if ok else 'HAS OVF!')
