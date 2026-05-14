import zipfile, re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
SRC = os.path.join(desktop, '瑞瑞月度彙報_美化版.pptx')
OUT = os.path.join(desktop, '瑞瑞月度工作彙報_美化版.pptx')
TMP = os.path.join(desktop, '__final_23.pptx')
with zipfile.ZipFile(SRC) as z:
    all_data = {n: z.read(n) for n in z.namelist()}
# Strategy: Keep only the FIRST occurrence of each slide number (1-23)
# Remove second occurrences and slides 24-28
# Also need to update Content_Types, rels, and presentation.xml
# Step 1: Identify all slide files and keep only first occurrence
slide_files = sorted([n for n in all_data.keys() if re.match(r'ppt/slides/slide\d+\.xml$', n)],
                    key=lambda x: int(re.search(r'\d+', x).group()))
print(f'Total slide files: {len(slide_files)}')
# Find first and second occurrences
seen = {}
first_slides = {}
for n in slide_files:
    num = re.search(r'\d+', n).group()
    if num not in seen:
        seen[num] = n
        first_slides[num] = n
    else:
        print(f'  DUPLICATE: {n} (first is {seen[num]})')
# Keep slides 1-23 (first occurrence)
keep_slides = {num: path for num, path in first_slides.items() if int(num) <= 23}
print(f'\nKeeping {len(keep_slides)} slide files: {sorted(keep_slides.keys())}')
# Step 2: Build new data dict without duplicate slides
new_data = {}
for n, c in all_data.items():
    # Skip duplicate slide files
    if n in slide_files:
        num = re.search(r'\d+', n).group()
        if int(num) > 23 or n != first_slides[num]:
            print(f'  REMOVING: {n}')
            continue
    # Skip slide rels for removed slides
    if '_rels/slide' in n:
        sn_match = re.search(r'slide(\d+)\.xml\.rels', n)
        if sn_match and (int(sn_match.group(1)) > 23 or 
                         f'slide{sn_match.group(1)}.xml' != first_slides.get(sn_match.group(1), '')):
            print(f'  REMOVING rels: {n}')
            continue
    new_data[n] = c
print(f'\nOriginal entries: {len(all_data)}, New entries: {len(new_data)}')
# Step 3: Fix Content_Types.xml
ct = new_data['[Content_Types].xml'].decode('utf-8')
# Keep only slide overrides for slides 1-23
ct_fixed = re.sub(r'<Override[^>]*PartName="/ppt/slides/slide(\d+)\.xml"[^>]*/>', 
                 lambda m: '' if int(m.group(1)) > 23 else m.group(0), ct)
new_data['[Content_Types].xml'] = ct_fixed.encode('utf-8')
# Step 4: Fix presentation.xml.rels - keep only slide relationships for slides 1-23
rels = new_data['ppt/_rels/presentation.xml.rels'].decode('utf-8')
# For each slide relationship, check if it points to a valid slide we kept
def fix_rel(m):
    rid = m.group(1)
    target = m.group(2)
    sn_match = re.search(r'slide(\d+)\.xml', target)
    if sn_match and int(sn_match.group(1)) <= 23:
        return m.group(0)
    else:
        print(f'  REMOVING rel: Id="{rid}" Target="{target}"')
        return ''
rels_fixed = re.sub(r'<Relationship\b([^>]*?)\btarget="(slides/slide\d+\.xml)"([^>]*?)/>', 
                    lambda m: m.group(0) if int(re.search(r'\d+', m.group(2)).group()) <= 23 else '', rels)
new_data['ppt/_rels/presentation.xml.rels'] = rels_fixed.encode('utf-8')
# Step 5: Fix presentation.xml - sldIdLst should already have 28 entries, remove extra
pres = new_data['ppt/presentation.xml'].decode('utf-8')
# Find all sldId entries
sldid_entries = list(re.finditer(r'<p:sldId\b[^>]*/>', pres))
print(f'\nOriginal sldId entries: {len(sldid_entries)}')
# We need to keep only the first 23
# But the sldId entries reference rIds - we need to know which rIds to keep
# Keep rId3-rId25 (23 slides)
rid_pattern = re.compile(r'rId(\d+)')
new_pres = pres
for i, entry in enumerate(reversed(sldid_entries)):
    rid_match = entry.group(0)
    rid_num = rid_match.split('rId')[1].split('"')[0]
    rid_int = int(''.join(c for c in rid_num if c.isdigit()))
    if rid_int > 25:  # rId26 and above - these are extra slides
        new_pres = new_pres[:entry.start()] + new_pres[entry.end():]
        print(f'  Removing sldId entry: {entry.group()[:60]}')
# Verify
remaining = re.findall(r'<p:sldId\b', new_pres)
print(f'Remaining sldId entries: {len(remaining)}')
new_data['ppt/presentation.xml'] = new_pres.encode('utf-8')
# Write
with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, c in new_data.items():
        z.writestr(n, c)
print(f'\nWritten: {os.path.getsize(TMP)}')
shutil.copy2(TMP, OUT)
print(f'Copied to: {OUT}')
# Verify with python-pptx
from pptx import Presentation
try:
    p = Presentation(OUT)
    print(f'\nSlides: {len(p.slides)}')
    ok = True
    for i, s in enumerate(p.slides):
        try:
            of = sum(1 for sh in s.shapes if hasattr(sh,'top') and hasattr(sh,'height') and (sh.top+sh.height)/914400 > 7.6)
            t = [sh.text.strip() for sh in s.shapes if hasattr(sh,'text') and sh.text.strip()]
            title = t[0][:55] if t else '[no text]'
        except Exception as e:
            title = f'[ERROR: {e}]'; of = 1
        st = 'OK' if of == 0 else 'OVF'
        if of > 0: ok = False
        print(f'{i+1:2d}. {st}  {title}')
    print()
    print('ALL OK!' if ok else 'HAS OVF!')
except Exception as e:
    print('ERROR:', e)
    import traceback
    traceback.print_exc()
