#!/usr/bin/env python3
import zipfile, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')
SRC = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_美化版.pptx'
TMP = r'C:\Users\wangzengzeng\Desktop\_fixed_slides.pptx'
with zipfile.ZipFile(SRC, 'r') as z:
    all_files = {name: z.read(name) for name in z.namelist()}
# Format: <Relationship Id="rId29" ... Target="slides/slide24.xml"/>
rels_raw = all_files['ppt/_rels/presentation.xml.rels'].decode('utf-8')
# Try both orderings
rels_a = re.findall(r'<Relationship[^>]+Id="(rId\d+)"[^>]+Target="slides/slide(\d+)\.xml"', rels_raw)
rels_b = re.findall(r'<Relationship[^>]+Target="slides/slide(\d+)\.xml"[^>]+Id="(rId\d+)"', rels_raw)
slide_rels = [(rid, sid) for sid, rid in rels_b]  # swap to (rId, slide)
print('Relationships:')
for rId, slide in slide_rels:
    print(f'  slide{slide} -> rId={rId}')
bad_rids = set()
for rId, slide in slide_rels:
    if int(slide) >= 24:
        bad_rids.add(rId)
print(f'Bad rIds: {bad_rids}')
new_files = {}
for name, data in all_files.items():
    m = re.match(r'ppt/slides/slide(\d+)\.xml$', name)
    if m and int(m.group(1)) >= 24: continue
    if 'ppt/slides/_rels/slide' in name:
        nm = re.search(r'slide(\d+)', name)
        if nm and int(nm.group(1)) >= 24: continue
    new_files[name] = data
rels_content = new_files['ppt/_rels/presentation.xml.rels'].decode('utf-8')
for rId in bad_rids:
    rels_content = re.sub(r'<Relationship[^>]+Id="' + re.escape(rId) + r'"[^>]*/>', '', rels_content)
new_files['ppt/_rels/presentation.xml.rels'] = rels_content.encode('utf-8')
pres_xml = new_files['ppt/presentation.xml'].decode('utf-8')
m = re.search(r'<p:sldIdLst>(.*?)</p:sldIdLst>', pres_xml, re.DOTALL)
if m:
    old = m.group(0)
    new = old
    for rId in bad_rids:
        new = re.sub(r'<p:sldId[^>]+r:id="' + re.escape(rId) + r'"[^>]*/>', '', new)
    pres_xml = pres_xml.replace(old, new)
    new_files['ppt/presentation.xml'] = pres_xml.encode('utf-8')
ct = new_files['[Content_Types].xml'].decode('utf-8')
for i in range(24, 31):
    ct = re.sub(r'<Override[^>]+slide' + str(i) + r'\.xml[^>]*/>', '', ct)
new_files['[Content_Types].xml'] = ct.encode('utf-8')
with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as zout:
    for name, data in new_files.items():
        zout.writestr(name, data)
print(f'Written: {os.path.getsize(TMP)} bytes')
from pptx import Presentation
p = Presentation(TMP)
print(f'Slides: {len(p.slides)}')
for i, sl in enumerate(p.slides):
    of = sum(1 for sh in sl.shapes if hasattr(sh,'top') and hasattr(sh,'height') and (sh.top+sh.height)/914400 > 7.6)
    t = [sh.text.strip() for sh in sl.shapes if hasattr(sh,'text') and sh.text.strip()]
    title = t[0][:50] if t else ''
    st = 'OK' if of==0 else 'OVF'
    print(f'S{i+1:2d}: {st} {title}')
