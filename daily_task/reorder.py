#!/usr/bin/env python3
"""Reorder slides in out.pptx using ZIP/XML manipulation"""
import sys, zipfile, shutil, os, re, io
from copy import deepcopy
import xml.etree.ElementTree as ET
sys.stdout.reconfigure(encoding='utf-8')
O=r'C:\Users\wangzengzeng\Desktop\out.pptx'
NS='http://schemas.openxmlformats.org/presentationml/2006/main'
R_NS='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
def qn(tag): return '{%s}%s' % (NS, tag)
# Read zip
with zipfile.ZipFile(O,'r') as z:
    all_files = {n: z.read(n) for n in z.namelist()}
pres_xml = all_files['ppt/presentation.xml']
pres_rels_xml = all_files['ppt/_rels/presentation.xml.rels']
# Parse rels to get rId->target mapping
rels_tree = ET.fromstring(pres_rels_xml)
rels_map = {}
for rel in rels_tree:
    rels_map[rel.attrib['Id']] = rel.attrib['Target']
# Parse presentation.xml
tree = ET.fromstring(pres_xml)
sldIdLst = tree.find('.//{%s}sldIdLst' % NS)
sldIds = sldIdLst.findall(qn('sldId'))
print(f'Slides in XML: {len(sldIds)}')
# Current: [0,1,2,...,26,27,28] (29 total)
# Target: [0..10, 27,28, 11..26] (move last 2 to pos 11-12)
target = list(range(11)) + [27, 28] + list(range(11, 27))
print(f'Target indices: {target}')
new_sldIds = [deepcopy(sldIds[i]) for i in target]
# Replace sldIdLst children
for sid in list(sldIdLst): sldIdLst.remove(sid)
for sid in new_sldIds: sldIdLst.append(sid)
# Serialize back
new_pres_xml = ET.tostring(tree, encoding='unicode')
# Fix namespaces (add declaration)
if not new_pres_xml.startswith('<?xml'):
    new_pres_xml = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + new_pres_xml
# Write new zip
all_files['ppt/presentation.xml'] = new_pres_xml.encode('utf-8')
with zipfile.ZipFile(O,'w',zipfile.ZIP_DEFLATED) as z:
    for fname, data in all_files.items():
        z.writestr(fname, data)
print('Done. Verifying...')
# Verify
with zipfile.ZipFile(O,'r') as z:
    v_pres = z.read('ppt/presentation.xml')
v_tree = ET.fromstring(v_pres)
v_sldIdLst = v_tree.find('.//{%s}sldIdLst' % NS)
v_ids = v_sldIdLst.findall(qn('sldId'))
print(f'Verified: {len(v_ids)} slides in presentation.xml')
for i,sid in enumerate(v_ids):
    rid = sid.attrib['{%s}id' % R_NS]
    target_file = rels_map.get(rid,'?')
    print(f'  Pos {i:2d}: rId={rid} -> {target_file}')
