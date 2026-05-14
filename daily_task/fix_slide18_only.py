import zipfile, re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
SRC = os.path.join(desktop, '瑞瑞月度工作彙報_美化版.pptx')
TMP = os.path.join(desktop, '_slide18_only.pptx')
with zipfile.ZipFile(SRC) as z:
    data = {n: z.read(n) for n in z.namelist()}
# First check slide names
s18 = data['ppt/slides/slide18.xml'].decode('utf-8')
# Check for spTree
print('Has spTree:', 'spTree' in s18)
print('Root tag:', re.match(r'<(\w+)', s18).group(1))
# If it's p:ssp, fix it to p:sld
if '<p:ssp' in s18 or '<p:sld' not in s18:
    print('Need to fix root element')
# Let's check what format the other slides use
s6 = data['ppt/slides/slide6.xml'].decode('utf-8')
print('Slide6 root:', re.match(r'<(\w+)', s6).group(1))
# Read slide 6 to understand valid structure
# Check if slide6 has cSld
print('Slide6 has cSld:', 'cSld' in s6)
print('Slide6 has spTree:', 'spTree' in s6)
