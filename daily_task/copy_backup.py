import shutil, os, glob

src = glob.glob(r'C:\Users\wangzengzeng\Desktop\*备份*.pptx')
if src:
    dst = r'C:\Users\wangzengzeng\Desktop\pptx_backup.pptx'
    shutil.copy2(src[0], dst)
    print(f'Copied: {src[0]} -> {dst}')
    print(f'Size: {os.path.getsize(dst)} bytes')
else:
    print('Backup file not found')
    # List desktop pptx files
    desk = glob.glob(r'C:\Users\wangzengzeng\Desktop\*.pptx')
    for f in desk:
        print(f)
