import zipfile, re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
SRC = os.path.join(desktop, '瑞瑞月度工作彙報_美化版.pptx')
TMP = os.path.join(desktop, '__slides_v4.pptx')
SLIDE_H = 6858000
with zipfile.ZipFile(SRC) as z:
    data = {n: z.read(n) for n in z.namelist()}
def fix_slide(xml):
    changes = []
    # Match <a:ext ... cy="..."/> within p:sp elements
    def fix_ext(m):
        full = m.group(0)
        cx = int(m.group(1)); cy = int(m.group(2))
        # Find the parent p:sp to get the y position
        # The context_before should give us the surrounding XML
        return full  # placeholder
    # More surgical: for shapes with cy=6858000 AND y position such that y+cy>slide_h
    # We need to find the y value from <a:off> and reduce cy accordingly
    def fix_shape_y(m):
        x=int(m.group(1)); y=int(m.group(2)); cx=int(m.group(3)); cy=int(m.group(4))
        bot = y + cy
        if cy == SLIDE_H and bot > SLIDE_H:
            new_cy = SLIDE_H - y
            if new_cy > 0:
                changes.append(f'  y={y/914400:.2f} cy={cy/914400:.2f}->{new_cy/914400:.2f} bot:{bot/914400:.2f}->{SLIDE_H/914400:.2f}')
                return f'x="{x}" y="{y}" cx="{cx}" cy="{new_cy}"'
        return f'x="{x}" y="{y}" cx="{cx}" cy="{cy}"'
    new_xml = re.sub(r'x="(\d+)" y="(\d+)" cx="(\d+)" cy="(\d+)"', fix_shape_y, xml)
    return new_xml, changes
for sn in ['slide12.xml','slide13.xml','slide22.xml','slide23.xml']:
    path = f'ppt/slides/{sn}'
    if path in data:
        content = data[path].decode('utf-8')
        new_content, changes = fix_slide(content)
        data[path] = new_content.encode('utf-8')
        if changes:
            print(f'{sn}: {len(changes)} fixes')
            for c in changes[:8]:
                print(c)
        else:
            print(f'{sn}: no changes needed')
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
