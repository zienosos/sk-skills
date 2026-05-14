import zipfile, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
fname = [f for f in os.listdir(desktop) if '美化版' in f and f.endswith('.pptx')][0]
SRC = os.path.join(desktop, fname)
TMP = os.path.join(desktop, '_clean_slides.pptx')
print('SRC:', SRC)
with zipfile.ZipFile(SRC) as z:
    data = {n: z.read(n) for n in z.namelist()}
rels = data['ppt/_rels/presentation.xml.rels'].decode('utf-8')
rids_to_remove = set()
# Try both orders
for m in re.finditer(r'Id="(rId\d+)"[^>]+Target="slides/slide(2[4-9])\.xml"', rels):
    rids_to_remove.add(m.group(1))
    print('R', m.group(1), '-> slide', m.group(2))
for m in re.finditer(r'Id="(rId\d+)"[^>]+Target="slides/slide30\.xml"', rels):
    rids_to_remove.add(m.group(1))
    print('R', m.group(1), '-> slide30')
print('Remove rIds:', rids_to_remove)
new_data = {}
for name, content in data.items():
    m = re.match(r'ppt/slides/slide(\d+)\.xml$', name)
    if m and int(m.group(1)) >= 24: print('Skip', name); continue
    m2 = re.match(r'ppt/slides/_rels/slide(\d+)\.xml\.rels$', name)
    if m2 and int(m2.group(1)) >= 24: print('Skip', name); continue
    new_data[name] = content
new_rels = rels
for rId in rids_to_remove:
    new_rels = re.sub(r'<Relationship[^>]+Id="' + re.escape(rId) + r'"[^>]*/>', '', new_rels)
new_data['ppt/_rels/presentation.xml.rels'] = new_rels.encode('utf-8')
pres = data['ppt/presentation.xml'].decode('utf-8')
for rId in rids_to_remove:
    pres = re.sub(r'<p:sldId[^>]+r:id="' + re.escape(rId) + r'"[^>]*/>', '', pres)
new_data['ppt/presentation.xml'] = pres.encode('utf-8')
ct = data['[Content_Types].xml'].decode('utf-8')
for i in range(24, 31):
    ct = re.sub(r'<Override[^>]+slide' + str(i) + r'\.xml[^>]*/>', '', ct)
new_data['[Content_Types].xml'] = ct.encode('utf-8')
with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, c in new_data.items():
        z.writestr(n, c)
print('Written:', os.path.getsize(TMP))
from pptx import Presentation
p = Presentation(TMP)
print('Slides:', len(p.slides))
ok = True
for i, s in enumerate(p.slides):
    of = sum(1 for sh in s.shapes if hasattr(sh,'top') and hasattr(sh,'height') and (sh.top+sh.height)/914400 > 7.6)
    t = [sh.text.strip() for sh in s.shapes if hasattr(sh,'text') and sh.text.strip()]
    title = t[0][:50] if t else ''
    st = 'OK' if of==0 else 'OVF'
    if of > 0: ok = False
    print(i+1, st, title)
print('ALL OK!' if ok else 'HAS OVERFLOW!')
