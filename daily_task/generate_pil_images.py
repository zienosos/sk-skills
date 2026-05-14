from PIL import Image, ImageDraw, ImageFont
import pandas as pd
import os

# Read Excel
excel_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"
files = [f for f in os.listdir(excel_path) if f.endswith('.xlsx') and '港澳' in f]
df_dict = pd.read_excel(os.path.join(excel_path, files[0]), sheet_name=None)

output_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"

# Font
font_path = 'C:/Windows/Fonts/msyh.ttc'
title_font = ImageFont.truetype(font_path, 24)
header_font = ImageFont.truetype(font_path, 16)
cell_font = ImageFont.truetype(font_path, 14)

# Colors
HEADER_BG = (74, 74, 74)
S_COLOR = (255, 179, 71)  # Orange
A_COLOR = (255, 255, 0)   # Yellow
D_COLOR = (255, 107, 107) # Red
WHITE = (255, 255, 255)

def draw_table(df, title, output_path):
    cols = ['cc姓名', 'cc所属TL组别', '等级', '配额', 'GMV', '转化率']
    df_show = df[cols].copy()
    
    # Calculate sizes
    col_widths = [120, 150, 60, 60, 100, 100]
    row_height = 40
    header_height = 50
    padding = 5
    
    table_width = sum(col_widths) + padding * 2
    table_height = header_height + row_height * len(df_show) + padding * 2
    
    # Image
    img_width = table_width + 40
    img_height = table_height + 80
    img = Image.new('RGB', (img_width, img_height), 'white')
    draw = ImageDraw.Draw(img)
    
    # Title
    draw.text((20, 20), title, font=title_font, fill='black')
    
    # Table position
    table_x = 20
    table_y = 60
    
    # Header
    x = table_x + padding
    y = table_y + padding
    draw.rectangle([x, y, x + table_width, y + header_height], fill=HEADER_BG)
    
    col_names = ['cc姓名', 'cc所属TL组别', '等级', '配额', 'GMV', '转化率']
    for i, (col_name, col_w) in enumerate(zip(col_names, col_widths)):
        draw.text((x + 10, y + 15), col_name, font=header_font, fill=WHITE)
        x += col_w
    
    # Rows
    y += header_height
    for idx, row in df_show.iterrows():
        # Row color based on grade
        grade = str(row['等级'])
        if grade == 'S':
            row_color = S_COLOR
        elif grade == 'A':
            row_color = A_COLOR
        else:
            row_color = D_COLOR
        
        draw.rectangle([table_x + padding, y, table_x + padding + table_width, y + row_height], fill=row_color)
        
        x = table_x + padding
        values = [str(row['cc姓名']), str(row['cc所属TL组别']), str(row['等级']), 
                   str(int(row['配额'])) if pd.notna(row['配额']) else '',
                   str(int(row['GMV'])) if pd.notna(row['GMV']) else '',
                   f"{row['转化率']:.2f}%" if pd.notna(row['转化率']) else '']
        
        for i, (val, col_w) in enumerate(zip(values, col_widths)):
            # Truncate if too long
            if len(val) > 8:
                val = val[:8] + '...'
            draw.text((x + 10, y + 12), val, font=cell_font, fill='black')
            x += col_w
        
        y += row_height
    
    # Border
    draw.rectangle([table_x + padding, table_y + padding, 
                   table_x + padding + table_width, y], outline='gray', width=2)
    
    img.save(output_path, 'PNG')
    print(f"Saved: {output_path}")

for sheet_name, df in df_dict.items():
    print(f"Processing: {sheet_name}")
    output_path = os.path.join(output_dir, f'{sheet_name}_清晰表.png')
    draw_table(df, f'{sheet_name} - 港澳CC配额报表', output_path)

print("Done!")
