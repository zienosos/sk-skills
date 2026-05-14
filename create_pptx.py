#!/usr/bin/env python3
import subprocess
import sys

# Read the JS file and check its content
with open('create_ruirui_ppt.js', 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

# Check if file ends properly
if not content.strip().endswith('pres.writeFile'):
    print("File ends with:", repr(content.strip()[-100:]))
else:
    print("File looks complete")
    print("Last 200 chars:", repr(content[-200:]))
