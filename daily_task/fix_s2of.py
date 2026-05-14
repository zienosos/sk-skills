import zipfile, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
fname = [f for f in os.listdir(desktop) if '美化版' in f and f.endswith('.pptx')][0]
SRC = os.path.join(desktop, fname)
TMP = os.path.join(desktop, '_s2fix.pptx')
with zipfile.ZipFile(SRC) as z:
    data = {n: z.read(n) for n in z.namelist()}
s2 = data['ppt/slides/slide2.xml'].decode('utf-8')
shapes = re.findall(r'<p:sp>(.*?)</p:sp>', s2, re.DOTALL)
print('Slide 2 shapes:')
for i, sh in enumerate(shapes):
    off = re.search(r'<a:off x="(\d+)" y="(\d+)"', sh)
    ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', sh)
    if off and ext:
        y = int(off.group(2))/914400
        h = int(ext.group(2))/914400
        bot = y + h
        texts = re.findall(r'<a:t>([^<]+)</a:t>', sh)
        t = ' | '.join(tx[:20] for tx in texts if tx.strip())[:40]
        flag = ' <<< OVF' if bot > 7.6 else ''
        print(f'  {i}: y={y:.2f} h={h:.2f} bot={bot:.2f} "{t}"{flag}')
# Fix: the bottom item (05不足反思) at y~6.6 needs to move up
# Find shapes with y > 6.0 (items at bottom row)
fixes = 0
for sh in shapes:
    off = re.search(r'<a:off x="(\d+)" y="(\d+)"', sh)
    ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', sh)
    if off and ext:
        y = int(off.group(2))
        h = int(ext.group(2))
        bot = (y + h)/914400
        if bot > 7.6:
            # Move up by 0.3 inches = 274320 EMUs
            delta = 274320
            new_y = y - delta
            s2 = s2.replace(f'y="{y}"', f'y="{new_y}"', 1)
            fixes += 1
            print(f'Fixed: y={y/914400:.2f} -> {new_y/914400:.2f}')
print(f'Total fixes: {fixes}')
data['ppt/slides/slide2.xml'] = s2.encode('utf-8')
with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, c in data.items():
        z.writestr(n, c)
print('Written:', os.path.getsize(TMP))
from pptx import Presentation
p = Presentation(TMP)
print('Verify:')
ok = True
for i, s in enumerate(p.slides):
    of = sum(1 for sh in s.shapes if hasattr(sh,'top') and hasattr(sh,'height') and (sh.top+sh.height)/914400 > 7.6)
    t = [sh.text.strip() for sh in s.shapes if hasattr(sh,'text') and sh.text.strip()]
    title = t[0][:50] if t else ''
    st = 'OK' if of==0 else 'OVF'
    if of > 0: ok = False
    print(i+1, st, title)
print('ALL OK!' if ok else 'HAS OVERFLOW!')
