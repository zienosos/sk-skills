import zipfile, re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
SRC = os.path.join(desktop, '_clean_slides.pptx')
TMP = os.path.join(desktop, '_slide2_fixed.pptx')
OUT = os.path.join(desktop, '瑞瑞月度工作彙報_美化版.pptx')
with zipfile.ZipFile(SRC) as z:
    data = {n: z.read(n) for n in z.namelist()}
s2 = data['ppt/slides/slide2.xml'].decode('utf-8')
shapes = re.findall(r'<p:sp>(.*?)</p:sp>', s2, re.DOTALL)
print('Analyzing slide 2:')
for i, sh in enumerate(shapes):
    off = re.search(r'<a:off x="(\d+)" y="(\d+)"', sh)
    ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', sh)
    texts = re.findall(r'<a:t>([^<]+)</a:t>', sh)
    t = ' | '.join(tx[:20] for tx in texts if tx.strip())[:40]
    if off and ext:
        y = int(off.group(2))
        h = int(ext.group(2))
        bot = (y + h) / 914400
        flag = ' <<< OVF' if bot > 7.6 else ''
        print(f'  S{i}: y={y/914400:.2f} h={h/914400:.2f} bot={bot:.2f} "{t}"{flag}')
print()
# Fix: shape 26 (content box at y=6.10 h=1.45) -> y=5.85 h=0.60
# Shape 28 (text at y=6.58 h=0.85) -> y=5.85 h=0.60
# Shape 24 (title bar at y=6.10 h=0.50) -> OK
# Shape 27 (subtitle at y=6.68) -> y=6.50
# Shape 25 (number at y=6.17) -> y=6.57
# Shape 29 (extra at y=5.62 h=0.50) -> OK
# EMUs
fixes = [
    (5570400, 486720, 0),   # shape 26: y=6.10->5.85, h=1.45->0.60 (y=5570400, h=1447200 for h=1.45=1324920)
    # Actually use exact values from output:
    # Shape 26: y=6.10 = 5570400, h=1.45 = 1324920 -> new h=0.60 = 548640
    # Shape 28: y=6.58 = 6013200, h=0.85 = 776880 -> new y=5.85 = 534600, new h=0.60 = 548640
]
# Get exact EMU values from the shapes
shape_data = []
for i, sh in enumerate(shapes):
    off = re.search(r'<a:off x="(\d+)" y="(\d+)"', sh)
    ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', sh)
    if off and ext:
        y = int(off.group(2))
        h = int(ext.group(2))
        bot = (y + h) / 914400
        texts = re.findall(r'<a:t>([^<]+)</a:t>', sh)
        t = ' | '.join(tx[:20] for tx in texts if tx.strip())[:40]
        shape_data.append({'i': i, 'y': y, 'h': h, 'bot': bot, 'text': t})
# Find shape 26 and 28
s26 = [s for s in shape_data if s['i'] == 26][0]
s28 = [s for s in shape_data if s['i'] == 28][0]
print(f'Shape 26: y={s26["y"]} h={s26["h"]} bot={s26["bot"]:.2f}')
print(f'Shape 28: y={s28["y"]} h={s28["h"]} bot={s28["bot"]:.2f}')
# Fix: reduce height of shape 26 from 1324920 to 548640 (0.60 inches), move to y=5.85=5346000
# Fix: move shape 28 to y=5.85=5346000, h=548640
new_s2 = s2
# Shape 26: change cy from 1324920 to 548640
new_s2 = new_s2.replace(f'cy="{s26["h"]}"', f'cy="548640"', 1)
# Shape 28: change y from 6013200 to 5346000, cy from 776880 to 548640
new_s2 = new_s2.replace(f'y="{s28["y"]}"', f'y="5346000"', 1)
new_s2 = new_s2.replace(f'cy="{s28["h"]}"', f'cy="548640"', 1)
# Verify
new_shapes = re.findall(r'<p:sp>(.*?)</p:sp>', new_s2, re.DOTALL)
print()
print('After fix:')
for i, sh in enumerate(new_shapes):
    off = re.search(r'<a:off x="(\d+)" y="(\d+)"', sh)
    ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', sh)
    if off and ext:
        y = int(off.group(2))
        h = int(ext.group(2))
        bot = (y + h) / 914400
        texts = re.findall(r'<a:t>([^<]+)</a:t>', sh)
        t = ' | '.join(tx[:20] for tx in texts if tx.strip())[:40]
        flag = ' <<< OVF' if bot > 7.6 else ''
        if flag or i in [26, 28]:
            print(f'  S{i}: y={y/914400:.2f} h={h/914400:.2f} bot={bot:.2f} "{t}"{flag}')
data['ppt/slides/slide2.xml'] = new_s2.encode('utf-8')
with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, c in data.items():
        z.writestr(n, c)
# Copy to OUT
shutil.copy(TMP, OUT)
print(f'Written to: {OUT}')
print(f'Size: {os.path.getsize(OUT):,} bytes')
# Verify
from pptx import Presentation
p = Presentation(OUT)
print(f'Slides: {len(p.slides)}')
ok = True
for i, s in enumerate(p.slides):
    of = sum(1 for sh in s.shapes if hasattr(sh,'top') and hasattr(sh,'height') and (sh.top+sh.height)/914400 > 7.6)
    t = [sh.text.strip() for sh in s.shapes if hasattr(sh,'text') and sh.text.strip()]
    title = t[0][:50] if t else ''
    st = 'OK' if of==0 else 'OVF'
    if of > 0: ok = False
    print(f'S{i+1:2d}: {st} {title}')
print('ALL OK!' if ok else 'HAS OVERFLOW!')
