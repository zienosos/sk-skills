import zipfile, re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
SRC = os.path.join(desktop, '瑞瑞月度工作彙報_美化版.pptx')
TMP = os.path.join(desktop, '__rels_fixed.pptx')
with zipfile.ZipFile(SRC) as z:
    data = {n: z.read(n) for n in z.namelist()}
# Current state:
# - 23 slide XML files (slide1-24 without slide19)
# - 23 sldId entries in presentation.xml
# - Relationships MISSING (0 slide entries)
# - Content_Types has 24 overrides
# Fix: rebuild rels from scratch
# First get all slide files present
slide_files = sorted([n for n in data.keys() if re.match(r'ppt/slides/slide\d+\.xml', n)],
                    key=lambda x: int(re.search(r'\d+', x).group()))
print('Slide files present:', [re.search(r'\d+', s).group() for s in slide_files])
# Rebuild presentation.xml.rels
# The existing rels file (check it)
try:
    existing_rels = data['ppt/_rels/presentation.xml.rels'].decode('utf-8')
    print('Existing rels length:', len(existing_rels))
    print('Existing rels (first 500):', existing_rels[:500])
except:
    print('No existing rels')
# Find the presentation.xml to understand rId mapping
pres = data['ppt/presentation.xml'].decode('utf-8')
sldId_ents = re.findall(r'<p:sldId\b[^>]*/>', pres)
print(f'\npresentation.xml has {len(sldId_ents)} sldId entries')
for i, e in enumerate(sldId_ents):
    print(f'  sldId[{i}]: {e}')
# rId numbers from sldId entries
rids = re.findall(r'r:id="rId(\d+)"', pres)
print(f'\nrIds referenced in presentation.xml: {rids}')
# Check what rIds exist in the rels
all_rels = data.get('ppt/_rels/presentation.xml.rels', b'').decode('utf-8')
existing_rids = re.findall(r'Id="rId(\d+)"', all_rels)
print(f'Existing rIds in rels: {existing_rids}')
# The rels are likely referencing slides with IDs like rId3, rId4...rId25
# The relationship file needs entries for each slide
# Let's rebuild the rels entries for slides
# Based on the sldId entries: rId3-rId25 (23 slides)
# We need to map: rId{N} -> slides/slide{N-2}.xml (if rId starts at 3)
# OR just build it properly
# The first sldId is id=256 r:id=rId3
# rId3 -> the first relationship entry
# Let's check existing non-slide relationships
all_rel_entries = re.findall(r'<Relationship\b[^>]*/>', all_rels)
print(f'\nAll relationship entries ({len(all_rel_entries)}):')
for r in all_rel_entries:
    print(f'  {r[:120]}')
