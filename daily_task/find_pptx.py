import glob, os

# Search for 瑞瑞 and 彙報 in desktop
patterns = [
    r'C:\Users\wangzengzeng\Desktop\*瑞瑞*',
    r'C:\Users\wangzengzeng\Desktop\*彙報*',
    r'C:\Users\wangzengzeng\Desktop\*月度*',
    r'C:\Users\wangzengzeng\Desktop\*汇报*',
    r'C:\Users\wangzengzeng\Desktop\*备份*',
    r'C:\Users\wangzengzeng\Desktop\*備份*',
]
for p in patterns:
    files = glob.glob(p)
    for f in files:
        try:
            sz = os.path.getsize(f)
            print(f'{sz:>12}  {f}')
        except:
            print(f'ERROR    {f}')

# Also list all non-temp pptx on desktop
print('\nAll real pptx on desktop:')
for f in glob.glob(r'C:\Users\wangzengzeng\Desktop\*.pptx'):
    try:
        sz = os.path.getsize(f)
        if not f.startswith(r'C:\Users\wangzengzeng\Desktop\~$'):
            print(f'{sz:>12}  {os.path.basename(f)}')
    except:
        pass
