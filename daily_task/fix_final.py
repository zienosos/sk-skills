#!/usr/bin/env python3
import zipfile, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')
SRC = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_美化版.pptx'
TMP = r'C:\Users\wangzengzeng\Desktop\_final_fixed.pptx'
with zipfile.ZipFile(SRC, 'r') as z:
    all_files = {name: z.read(name) for name in z.namelist()}
pres_rels = all_files['ppt/_rels/presentation.xml.rels'].decode('utf-8')
slide_rels = re.findall(r'<Relationship[^>]+Type="[^"]*slide(\d+)"[^>]+Id="(rId\d+)"', pres_rels)
bad_rids = set()
for sn, rid in slide_rels:
    if int(sn) >= 24:
        bad_rids.add(rid)
print('Bad rIds:', bad_rids)
new_files = {}
for name, data in all_files.items():
    m = re.match(r'ppt/slides/slide(\d+)\.xml$', name)
    if m and int(m.group(1)) >= 24:
        print('RM slide xml:', name); continue
    if 'ppt/slides/_rels/slide' in name:
        nm = re.search(r'slide(\d+)', name)
        if nm and int(nm.group(1)) >= 24:
            print('RM slide rels:', name); continue
    new_files[name] = data
rels_content = new_files['ppt/_rels/presentation.xml.rels'].decode('utf-8')
for rId in bad_rids:
    new_rel = r'<Relationship[^>]+Id="' + re.escape(rId) + r'"[^>]*/>'
    rels_content = re.sub(new_rel, '', rels_content)
new_files['ppt/_rels/presentation.xml.rels'] = rels_content.encode('utf-8')
pres_xml = new_files['ppt/presentation.xml'].decode('utf-8')
m = re.search(r'<p:sldIdLst>(.*?)</p:sldIdLst>', pres_xml, re.DOTALL)
if m:
    old_lst = m.group(0)
    new_lst = old_lst
    for rId in bad_rids:
        pat = r'<p:sldId[^>]+r:id="' + re.escape(rId) + r'"[^>]*/>'
        new_lst = re.sub(pat, '', new_lst)
    new_pres = pres_xml.replace(old_lst, new_lst)
    new_files['ppt/presentation.xml'] = new_pres.encode('utf-8')
    print('Updated sldIdLst')
ct = new_files['[Content_Types].xml'].decode('utf-8')
for i in range(24, 31):
    ct = re.sub(r'<Override[^>]+slide' + str(i) + r'\.xml[^>]*/>', '', ct)
new_files['[Content_Types].xml'] = ct.encode('utf-8')
with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as zout:
    for name, data in new_files.items():
        zout.writestr(name, data)
print('Written:', os.path.getsize(TMP), 'bytes')
from pptx import Presentation
p = Presentation(TMP)
print('Slides:', len(p.slides))
for i, sl in enumerate(p.slides):
    of = sum(1 for sh in sl.shapes if hasattr(sh,'top') and hasattr(sh,'height') and (sh.top+sh.height)/914400 > 7.6)
    txts = [sh.text.strip() for sh in sl.shapes if hasattr(sh,'text') and sh.text.strip()]
    title = txts[0][:45] if txts else '(no text)'
    st = 'OK' if of==0 else 'OVF('+str(of)+')'
    print('S%2d: %s %s' % (i+1, st, title))
print('Done!')
