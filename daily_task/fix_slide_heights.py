import zipfile, re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
SRC = os.path.join(desktop, '瑞瑞月度工作彙報_美化版.pptx')
TMP = os.path.join(desktop, '__slides_v5.pptx')
SLIDE_H = 6858000  # 7.5 inches
with zipfile.ZipFile(SRC) as z:
    data = {n: z.read(n) for n in z.namelist()}
def fix_slide(xml):
    changes = []
    # Find all p:sp shapes
    def fix_sp(sp):
        off_m = re.search(r'<a:off x="(\d+)" y="(\d+)"', sp)
        ext_m = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', sp)
        if not off_m or not ext_m:
            return sp
        y = int(off_m.group(2))
        cx = int(ext_m.group(1)); cy = int(ext_m.group(2))
        bot = y + cy
        if cy == SLIDE_H and bot > SLIDE_H:
            new_cy = SLIDE_H - y
            if new_cy > 500000:  # at least 0.5 inches
                changes.append(f'  y={y/914400:.2f} cy={cy/914400:.2f}->{new_cy/914400:.2f}')
                new_sp = sp.replace(f'cy="{cy}"', f'cy="{new_cy}"', 1)
                return new_sp
        return sp
    new_xml = re.sub(r'<p:sp>(.*?)</p:sp>', lambda m: fix_sp(m.group(0), ), xml, flags=re.DOTALL)
    return new_xml, changes
for sn in ['slide12.xml','slide13.xml','slide22.xml','slide23.xml']:
    path = f'ppt/slides/{sn}'
    if path in data:
        content = data[path].decode('utf-8')
        new_content, changes = fix_slide(content)
        data[path] = new_content.encode('utf-8')
        print(f'{sn}: {len(changes)} fixes')
        for c in changes:
            print(c)
    else:
        print(f'{sn} NOT FOUND')
with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, c in data.items():
        z.writestr(n, c)
print('Written:', os.path.getsize(TMP))
shutil.copy2(TMP, SRC)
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
