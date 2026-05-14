#!/usr/bin/env python3
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
desk = r'C:\Users\wangzengzeng\Desktop'
for f in os.listdir(desk):
    if f.endswith('.pptx') and '月度彙報' in f:
        path = os.path.join(desk, f)
        print(repr(path), f'{os.path.getsize(path):,} bytes')
