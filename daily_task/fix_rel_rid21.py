import zipfile, re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
SRC = os.path.join(desktop, '__slide19_removed.pptx')
TMP = os.path.join(desktop, '__final23.pptx')
OUT = os.path.join(desktop, '瑞瑞月度工作彙報_美化版.pptx')
with zipfile.ZipFile(SRC) as z:
    data = {n: z.read(n) for n in z.namelist()}
# Fix 1: Remove rId21 → slide19 from rels
rels = data['ppt/_rels/presentation.xml.rels'].decode('utf-8')
# Remove the rId21 relationship entry
rels_fixed = re.sub(r'<Relationship[^>]*Id="rId21"[^>]*/>', '', rels)
# Also remove rId20 if it exists (the NEW slide18 relationship that was added by fix_s18_v2)
# rId20 -> slide18 (this is the NEW slide content, but we want to keep it)
# Actually rId20 -> slide18 is correct (the new content we added)
print('rId21 removed from rels:', 'rId21' not in rels_fixed)
# Fix 2: Remove the sldId entry that uses rId21 from presentation.xml
pres = data['ppt/presentation.xml'].decode('utf-8')
# Remove the sldId that uses rId21
pres_fixed = re.sub(r'<p:sldId[^>]*r:id="rId21"[^>]*/>', '', pres)
print('rId21 sldId removed:', 'rId21' not in pres_fixed)
# Verify: count remaining sldIds
remaining_sldids = re.findall(r'<p:sldId\b', pres_fixed)
print(f'Remaining sldId entries: {len(remaining_sldids)}')
# Now update the data
data['ppt/_rels/presentation.xml.rels'] = rels_fixed.encode('utf-8')
data['ppt/presentation.xml'] = pres_fixed.encode('utf-8')
# Also remove slide24.xml since it's the duplicate old slide
if 'ppt/slides/slide24.xml' in data:
    del data['ppt/slides/slide24.xml']
    print('Removed slide24.xml')
if 'ppt/slides/_rels/slide24.xml.rels' in data:
    del data['ppt/slides/_rels/slide24.xml.rels']
    print('Removed slide24.xml.rels')
# Remove rId29 from rels (points to slide24 which we're removing)
rels_fixed2 = data['ppt/_rels/presentation.xml.rels'].decode('utf-8')
rels_fixed2 = re.sub(r'<Relationship[^>]*Id="rId29"[^>]*/>', '', rels_fixed2)
data['ppt/_rels/presentation.xml.rels'] = rels_fixed2.encode('utf-8')
print('rId29 removed from rels:', 'rId29' not in data['ppt/_rels/presentation.xml.rels'].decode('utf-8'))
# Remove sldId that uses rId29 (points to removed slide24)
pres_fixed2 = data['ppt/presentation.xml'].decode('utf-8')
pres_fixed2 = re.sub(r'<p:sldId[^>]*r:id="rId29"[^>]*/>', '', pres_fixed2)
data['ppt/presentation.xml'] = pres_fixed2.encode('utf-8')
remaining_sldids2 = re.findall(r'<p:sldId\b', pres_fixed2)
print(f'Remaining sldId entries after removing rId29: {len(remaining_sldids2)}')
# Write
with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, c in data.items():
        z.writestr(n, c)
print('Written:', os.path.getsize(TMP))
shutil.copy2(TMP, OUT)
print('Copied to OUT')
# Verify with python-pptx
from pptx import Presentation
try:
    p = Presentation(OUT)
    print('Slides:', len(p.slides))
    ok = True
    for i, s in enumerate(p.slides):
        try:
            of = sum(1 for sh in s.shapes if hasattr(sh,'top') and hasattr(sh,'height') and (sh.top+sh.height)/914400 > 7.6)
            t = [sh.text.strip() for sh in s.shapes if hasattr(sh,'text') and sh.text.strip()]
            title = t[0][:50] if t else '[no text]'
        except Exception as e:
            title = f'[ERROR: {e}]'
            of = 1
        st = 'OK' if of == 0 else 'OVF'
        if of > 0: ok = False
        print(f'{i+1:2d}. {st}  {title}')
    print()
    print('ALL OK!' if ok else 'HAS OVF!')
except Exception as e:
    print('Verify failed:', e)
    import traceback
    traceback.print_exc()
