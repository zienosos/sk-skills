import zipfile, re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
# Check available backup files
for f in os.listdir(desktop):
    if f.endswith('.pptx') and ('_final' in f or '_clean' in f or '_slide' in f):
        fp = os.path.join(desktop, f)
        print(f'{f}: {os.path.getsize(fp)}')
# Also check workspace
wd = r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task'
for f in os.listdir(wd):
    if f.endswith('.pptx'):
        fp = os.path.join(wd, f)
        print(f'daily_task/{f}: {os.path.getsize(fp)}')
# Check the current 美化版
SRC = os.path.join(desktop, '瑞瑞月度工作彙報_美化版.pptx')
with zipfile.ZipFile(SRC) as z:
    slides = [n for n in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml', n)]
    print(f'\nCurrent 美化版 has {len(slides)} slides:')
    for s in sorted(slides):
        print(f'  {s}')
    # Check slide IDs
    pres = z.read('ppt/presentation.xml').decode('utf-8')
    sldIds = re.findall(r'<p:sldId\b[^>]*/>', pres)
    print(f'\npresentation.xml has {len(sldIds)} sldId entries')
    # Check rels
    rels = z.read('ppt/_rels/presentation.xml.rels').decode('utf-8')
    rel_entries = re.findall(r'<Relationship[^>]+target="slides/slide(\d+)\.xml"[^>]*/>', rels)
    print(f'Relationship entries for slides: {rel_entries}')
    # Check Content_Types
    ct = z.read('[Content_Types].xml').decode('utf-8')
    slide_overrides = re.findall(r'<Override PartName="(/ppt/slides/slide\d+\.xml)"', ct)
    print(f'\nContent_Types slide overrides: {len(slide_overrides)}')
