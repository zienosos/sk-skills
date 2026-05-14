import zipfile, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
f = os.path.join(desktop, '瑞瑞月度工作彙報_美化版.pptx')
with zipfile.ZipFile(f) as z:
    s12 = z.read('ppt/slides/slide12.xml').decode('utf-8')
shapes = re.findall(r'<p:sp>(.*?)</p:sp>', s12, re.DOTALL)
print(f'Slide 12: {len(shapes)} shapes')
for i, sh in enumerate(shapes):
    off = re.search(r'<a:off[^>]+>', sh)
    ext = re.search(r'<a:ext[^>]+>', sh)
    if off and ext:
        y_m = re.search(r'y="(\d+)"', off.group())
        cy_m = re.search(r'cy="(\d+)"', ext.group())
        if y_m and cy_m:
            y = int(y_m.group(1))
            cy = int(cy_m.group(1))
            bot = (y+cy)/914400
            t = [x for x in re.findall(r'<a:t>([^<]+)</a:t>', sh) if x.strip()]
            text = ' | '.join(tx[:15] for tx in t[:3])[:40]
            flag = ' <<<OVF' if bot > 7.6 else ''
            print(f'  S{i}: y={y/914400:.2f} cy={cy/914400:.2f} bot={bot:.2f}{flag} "{text}"')
            if bot > 7.6:
                print(f'    OFF: {off.group()[:60]}')
                print(f'    EXT: {ext.group()[:60]}')
