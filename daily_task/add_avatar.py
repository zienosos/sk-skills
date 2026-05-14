#!/usr/bin/env python3
import zipfile, shutil, re, sys, os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
sys.stdout.reconfigure(encoding='utf-8')

SRC = r'C:\Users\wangzengzeng\Desktop\in.pptx'
OUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞本週學習彙報_新.pptx'
AVATAR_OUT = r'C:\Users\wangzengzeng\Desktop\ruirui_avatar.jpg'

# Step 1: Extract avatar image from original
with zipfile.ZipFile(SRC, 'r') as z:
    avatar_data = z.read('ppt/media/image1.jpeg')
    with open(AVATAR_OUT, 'wb') as f:
        f.write(avatar_data)
    print(f'Extracted avatar: {len(avatar_data)} bytes -> {AVATAR_OUT}')

# Step 2: Add image to slide 3 of OUT PPTX
# The image in original was at: x=822960, y=1554480, cx=2743200, cy=2684432 (EMUs)
# In inches: x=0.90, y=1.70, w=3.00, h=2.94

from pptx import Presentation
from pptx.util import Inches

prs = Presentation(OUT)
slide3 = prs.slides[2]  # 0-indexed

# Add the avatar image to slide 3
# In pptx, images are added to a slide's part. We need to add the image to the slide's image list
slide = slide3
# Get the slide's part
slide_part = slide.part

# Add image to the package
# The correct way: add to slide.part.related_parts['image']
# Actually use: slide.shapes.add_picture()
img_path = AVATAR_OUT
# Position: left=0.9 inches, top=1.7 inches, width=3.0 inches (height auto)
slide.shapes.add_picture(img_path, Inches(0.9), Inches(1.7), Inches(3.0))

prs.save(OUT)
print(f'Added avatar to slide 3. Total slides: {len(prs.slides)}')

# Also check total file size
print(f'Output size: {os.path.getsize(OUT):,} bytes')
