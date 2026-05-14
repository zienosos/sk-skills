import zipfile, re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
files = [f for f in os.listdir(desktop) if f.endswith('.pptx')]
print('Desktop files:')
for f in sorted(files):
    fp = os.path.join(desktop, f)
    print(f'  {os.path.getsize(fp):>12,} bytes  {f}')
