#!/usr/bin/env python3
"""Inspect actual XML structure of in.pptx"""
from pptx import Presentation
from lxml import etree
import sys
sys.stdout.reconfigure(encoding='utf-8')

prs = Presentation(r'C:\Users\wangzengzeng\Desktop\in.pptx')

NS_P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
NS_R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'

sldIdLst = prs.part._element.find('.//{%s}sldIdLst' % NS_P)
all_ids = list(sldIdLst)
print(f'Total XML IDs: {len(all_ids)}')
print(f'prs.slides count: {len(prs.slides)}')

# Map XML index -> r:id
id_map = {}
for i, el in enumerate(all_ids):
    r_id = el.get('{%s}id' % NS_R)
    id_map[i] = r_id
    print(f'  XML {i:2d}: rId={r_id}')
