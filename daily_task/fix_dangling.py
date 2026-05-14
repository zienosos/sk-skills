import zipfile, re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
SRC = os.path.join(desktop, '__slide19_removed.pptx')
TMP = os.path.join(desktop, '__dangling_fixed.pptx')
with zipfile.ZipFile(SRC) as z:
    data = {n: z.read(n) for n in z.namelist()}
# Check for dangling rIds in presentation.xml that don't exist in rels
pres = data['ppt/presentation.xml'].decode('utf-8')
rels = data['ppt/_rels/presentation.xml.rels'].decode('utf-8')
slide_rels = re.findall(r'Id="(rId\d+)"[^>]*Target="slides/slide(\d+)\.xml"', rels)
rid_to_slide = {r[0]: r[1] for r in slide_rels}
rids_in_pres = re.findall(r'r:id="(rId\d+)"', pres)
print('rIds in sldIdLst:', rids_in_pres)
print('Slide rels:', len(slide_rels))
missing = [r for r in rids_in_pres if r not in rid_to_slide]
print('Missing rels:', missing)
# Also check [Content_Types].xml
ct = data['[Content_Types].xml'].decode('utf-8')
ct_slides = re.findall(r'PartName="/ppt/slides/slide(\d+)\.xml"', ct)
print(f'\nContent_Types slide entries: {len(ct_slides)}')
ct_duplicates = set([s for s in ct_slides if ct_slides.count(s)>1])
print(f'CT duplicates: {ct_duplicates}')
# The fix: ensure all rIds in sldIdLst have corresponding rels
# For missing rIds, we need to either:
# 1. Add the missing rel entries, OR
# 2. Remove the sldId entries that reference missing rIds
# Option 2 is cleaner - just remove dangling sldId entries
new_pres = pres
for rid in missing:
    new_pres = re.sub(r'<p:sldId\b[^>]*r:id="' + rid + r'"[^>]*/>', '', new_pres)
    print(f'Removed sldId for {rid}')
# Verify
new_rids = re.findall(r'r:id="(rId\d+)"', new_pres)
still_missing = [r for r in new_rids if r not in rid_to_slide]
print(f'After fix - still missing: {still_missing}')
print(f'SldId count: {len(re.findall(r"<p:sldId\b", new_pres))}')
data['ppt/presentation.xml'] = new_pres.encode('utf-8')
# Write
with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, c in data.items():
        z.writestr(n, c)
print('Written:', os.path.getsize(TMP))
shutil.copy2(TMP, SRC)
print('Copied to SRC')
# Now verify we can open it
from pptx import Presentation
try:
    p = Presentation(SRC)
    print('Slides:', len(p.slides))
    print('SUCCESS - file is valid!')
except Exception as e:
    print('ERROR:', e)
