import zipfile, re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
# Compare: original 28-slide (彙報_美化版) vs current 23-slide (工作彙報_美化版)
SRC28 = os.path.join(desktop, '瑞瑞月度彙報_美化版.pptx')
SRC23 = os.path.join(desktop, '瑞瑞月度工作彙報_美化版.pptx')
with zipfile.ZipFile(SRC28) as z28, zipfile.ZipFile(SRC23) as z23:
    s28 = {n: z28.read(n) for n in z28.namelist()}
    s23 = {n: z23.read(n) for n in z23.namelist()}
# Get slide content from 28-slide version (slides 15 and 16 are the team observations)
for sn in ['slide15.xml', 'slide16.xml']:
    path = f'ppt/slides/{sn}'
    if path in s28:
        content = s28[path].decode('utf-8')
        texts = re.findall(r'<a:t>([^<]+)</a:t>', content)
        print(f'\n=== {sn} from 28-slide version ===')
        for t in texts[:20]:
            if t.strip():
                print(f'  {repr(t.strip()[:60])}')
    else:
        print(f'\n{path} NOT FOUND in 28-slide version')
# Now check what slide 18 content is in the 23-slide version
path18 = 'ppt/slides/slide18.xml'
if path18 in s23:
    content = s23[path18].decode('utf-8')
    print(f'\n=== slide18 from 23-slide version ===')
    texts = re.findall(r'<a:t>([^<]+)</a:t>', content)
    for t in texts[:15]:
        if t.strip():
            print(f'  {repr(t.strip()[:60])}')
