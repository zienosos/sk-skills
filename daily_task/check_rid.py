import zipfile, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
f = os.path.join(desktop, '__slide19_removed.pptx')
with zipfile.ZipFile(f) as z:
    rels = z.read('ppt/_rels/presentation.xml.rels').decode('utf-8')
    pres = z.read('ppt/presentation.xml').decode('utf-8')
# Find rId21 in rels
rid21 = re.search(r'Id="rId21"[^/]*/>', rels)
print('rId21 rel entry:', rid21.group()[:120] if rid21 else 'NOT FOUND')
# Which sldId uses rId21?
sldid21 = re.search(r'r:id="rId21"', pres)
print('sldId using rId21:', sldid21.group() if sldid21 else 'NOT FOUND')
# List all slide rels
slide_rels = re.findall(r'Id="rId(\d+)"[^>]*Target="slides/slide(\d+)\.xml"', rels)
print(f'\nSlide relationships ({len(slide_rels)}):')
for rid, sn in slide_rels:
    print(f'  rId{rid} -> slide{sn}')
# rIds used in sldId entries
rids_in_pres = re.findall(r'r:id="rId(\d+)"', pres)
print(f'\nrIds in sldId ({len(rids_in_pres)}):')
for r in rids_in_pres:
    in_rels = any(r == rid for rid, _ in slide_rels)
    status = 'OK' if in_rels else 'MISSING'
    print(f'  rId{r}: {status}')
