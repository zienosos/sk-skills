from PIL import Image, ImageDraw, ImageFont
import pandas as pd
import os

# Read Excel
excel_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"
files = [f for f in os.listdir(excel_path) if f.endswith('.xlsx') and '港澳' in f]
df_dict = pd.read_excel(os.path.join(excel_path, files[0]), sheet_name=None)

output_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink"

# Font
font_path = 'C:/Windows/Fonts/msyh.ttc'
title_font = ImageFont.truetype(font_path, 18)
header_font = ImageFont.truetype(font_path, 11)
cell_font = ImageFont.truetype(font_path, 10)

# Colors
HEADER_BG = (74, 74, 74)
S_COLOR = (255, 179, 71)  # Orange
A_COLOR = (255, 255, 0)   # Yellow
D_COLOR = (255, 107, 107) # Red
C_COLOR = (255, 200, 200) # Light red for C
B_COLOR = (255, 180, 180) # Light red for B
WHITE = (255, 255, 255)

def get_grade_color(grade):
    grade = str(grade).strip()
    if grade == 'S':
        return S_COLOR
    elif grade == 'A':
        return A_COLOR
    elif grade == 'B':
        return B_COLOR
    elif grade == 'C':
        return C_COLOR
    else:
        return D_COLOR

def draw_table(df, title, output_path):
    # Include all columns: cc姓名, 等级, 配额, GMV, 转化率, 分子, 分母, 配额规则
    cols = ['cc姓名', '等级', '配额', 'GMV', '转化率', '分子', '分母', '配额规则']
    
    # Calculate sizes - make table wider and rows fit
    col_widths = [70, 40, 40, 70, 60, 50, 50, 280]  # Quota rule is wide
    row_height = 28
    header_height = 32
    padding = 3
    
    table_width = sum(col_widths) + padding * 2
    table_height = header_height + row_height * len(df) + padding * 2
    
    # Image
    img_width = table_width + 40
    img_height = table_height + 70
    img = Image.new('RGB', (img_width, img_height), 'white')
    draw = ImageDraw.Draw(img)
    
    # Title
    draw.text((20, 15), title, font=title_font, fill='black')
    
    # Table position
    table_x = 20
    table_y = 55
    
    # Header
    x = table_x + padding
    y = table_y + padding
    draw.rectangle([x, y, x + table_width, y + header_height], fill=HEADER_BG)
    
    col_names = ['cc姓名', '等级', '配额', 'GMV', '转化率', '分子', '分母', '配额规则']
    for i, (col_name, col_w) in enumerate(zip(col_names, col_widths)):
        draw.text((x + 5, y + 8), col_name, font=header_font, fill=WHITE)
        x += col_w
    
    # Rows
    y += header_height
    for idx, row in df.iterrows():
        row_color = get_grade_color(row['等级'])
        
        draw.rectangle([table_x + padding, y, table_x + padding + table_width, y + row_height], fill=row_color)
        
        x = table_x + padding
        gmv = int(row['GMV']) if pd.notna(row['GMV']) else 0
        quota = int(row['配额']) if pd.notna(row['配额']) else 0
        rate = f"{row['转化率']:.2f}%" if pd.notna(row['转化率']) else "0.00%"
        molecule = int(row['分子']) if pd.notna(row['分子']) else 0
        denominator = int(row['分母']) if pd.notna(row['分母']) else 0
        quota_rule = str(row['配额规则']) if pd.notna(row['配额规则']) else ""
        # Shorten quota rule if too long
        if len(quota_rule) > 35:
            quota_rule = quota_rule[:35] + "..."
        
        values = [str(row['cc姓名'])[:6], str(row['等级']), 
                   str(quota), str(gmv), rate,
                   str(molecule), str(denominator), quota_rule]
        
        for i, (val, col_w) in enumerate(zip(values, col_widths)):
            draw.text((x + 5, y + 6), val, font=cell_font, fill='black')
            x += col_w
        
        y += row_height
    
    # Border
    draw.rectangle([table_x + padding, table_y + padding, 
                   table_x + padding + table_width, y], outline='gray', width=1)
    
    img.save(output_path, 'PNG')
    print(f"Saved: {output_path}, rows: {len(df)}")

for sheet_name, df in df_dict.items():
    print(f"Processing: {sheet_name}, {len(df)} rows")
    output_path = os.path.join(output_dir, f'{sheet_name}_complete.png')
    draw_table(df, f'{sheet_name} - 港澳CC配额报表', output_path)

print("Done!")
