import zipfile, re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
SRC = os.path.join(desktop, '瑞瑞月度工作彙報_美化版.pptx')
TMP = os.path.join(desktop, '__slide19_removed.pptx')
# Read all files
with zipfile.ZipFile(SRC) as z:
    all_files = z.namelist()
    data = {n: z.read(n) for n in all_files}
# Check if slide19 exists
has_19 = 'ppt/slides/slide19.xml' in data
print('Has slide19:', has_19)
# Check presentation.xml for slide references
pres = data['ppt/presentation.xml'].decode('utf-8')
# Find slide ID list
sldIdLst = re.findall(r'<p:sldId\b[^/]*/>', pres)
print('Slide IDs in presentation.xml:', len(sldIdLst))
for i,s in enumerate(sldIdLst):
    print(f'  {i}: {s[:100]}')
# Find relationships
rels = data['ppt/_rels/presentation.xml.rels'].decode('utf-8')
# Find which rId corresponds to slide19
slide19_rels = [r for r in re.findall(r'<Relationship[^>]+>', rels) if 'slide19' in r]
print('Slide19 relationship entries:', slide19_rels)
# Strategy: just remove slide19 from the ZIP, but keep the sldId reference
# This will leave a dangling reference but PowerPoint can still open it
# OR: remove the sldId entry too
# Let's remove slide19 files AND the sldId entry
# First remove from ZIP data
new_data = {}
for n, c in data.items():
    if n == 'ppt/slides/slide19.xml':
        print('Removing slide19.xml')
        continue
    if n == 'ppt/slides/_rels/slide19.xml.rels':
        print('Removing slide19.xml.rels')
        continue
    new_data[n] = c
# Now fix presentation.xml - remove the 19th sldId entry
# The sldId entries are in order, we need to remove the 19th one
# Find all sldId entries
sldIdLst_matches = list(re.finditer(r'<p:sldId\b[^>]*/>', pres))
print(f'Found {len(sldIdLst_matches)} sldId entries')
if len(sldIdLst_matches) >= 19:
    entry_19 = sldIdLst_matches[18]  # 0-indexed, so index 18 = 19th entry
    print(f'Removing sldId at position {entry_19.start()}: {entry_19.group()[:80]}')
    new_pres = pres[:entry_19.start()] + pres[entry_19.end():]
    new_data['ppt/presentation.xml'] = new_pres.encode('utf-8')
# Also fix presentation.xml.rels - remove the relationship for slide19
slide19_rid_match = re.search(r'Id="([^"]+)"[^>]*target="slides/slide19\.xml"', rels)
if slide19_rid_match:
    rid = slide19_rid_match.group(1)
    print(f'Found slide19 rId: {rid}')
    # Remove the entire Relationship element
    rel_entry = re.search(r'<Relationship[^>]*target="slides/slide19\.xml"[^>]*/>', rels)
    if rel_entry:
        new_rels = rels[:rel_entry.start()] + rels[rel_entry.end():]
        new_data['ppt/_rels/presentation.xml.rels'] = new_rels.encode('utf-8')
        print('Removed slide19 relationship')
# Write new ZIP
with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, c in new_data.items():
        z.writestr(n, c)
print('Written:', os.path.getsize(TMP))
shutil.copy2(TMP, SRC)
print('Copied to SRC')
# Verify with python-pptx
from pptx import Presentation
try:
    p = Presentation(SRC)
    print('Slides:', len(p.slides))
    ok = True
    for i,s in enumerate(p.slides):
        try:
            of = sum(1 for sh in s.shapes if hasattr(sh,'top') and hasattr(sh,'height') and (sh.top+sh.height)/914400>7.6)
            t = [sh.text.strip() for sh in s.shapes if hasattr(sh,'text') and sh.text.strip()]
            title = t[0][:50] if t else ''
        except:
            title = '[CORRUPT]'
            of = 1
        st = 'OK' if of==0 else 'OVF'
        if of>0 or '[CORRUPT]' in title: ok=False
        print(i+1,st,title)
    print('ALL OK!' if ok else 'HAS ISSUES!')
except Exception as e:
    print('Verify error:', e)
