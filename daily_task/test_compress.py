import pandas as pd
from PIL import Image
import os

# Read Excel
excel_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"
files = [f for f in os.listdir(excel_path) if f.endswith('.xlsx') and '港澳' in f]
df_dict = pd.read_excel(os.path.join(excel_path, files[0]), sheet_name=None)

output_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output_small"
os.makedirs(output_dir, exist_ok=True)

FONT_PATH = 'C:/Windows/Fonts/msyh.ttc'
from PIL import ImageDraw, ImageFont
TITLE_FONT = ImageFont.truetype(FONT_PATH, 14)
HEADER_FONT = ImageFont.truetype(FONT_PATH, 9)
CELL_FONT = ImageFont.truetype(FONT_PATH, 8)

HEADER_BG = (74, 74, 74)
S_COLOR = (255, 179, 71)
A_COLOR = (255, 255, 0)
D_COLOR = (255, 107, 107)
C_COLOR = (255, 200, 200)
B_COLOR = (255, 180, 180)
WHITE = (255, 255, 255)

def get_grade_color(grade):
    grade = str(grade).strip()
    if grade == 'S': return S_COLOR
    elif grade == 'A': return A_COLOR
    elif grade == 'B': return B_COLOR
    elif grade == 'C': return C_COLOR
    else: return D_COLOR

def draw_small_table(df, title, output_path):
    df = df.sort_values('转化率', ascending=False)
    cols = ['cc姓名', '等级', '配额', 'GMV', '转化率', '分子', '分母', '配额规则']
    col_widths = [50, 30, 30, 50, 45, 35, 35, 200]
    row_height = 20
    header_height = 24
    padding = 2
    
    table_width = sum(col_widths) + padding * 2
    table_height = header_height + row_height * len(df) + padding * 2
    img_width = table_width + 30
    img_height = table_height + 50
    
    img = Image.new('RGB', (img_width, img_height), 'white')
    draw = ImageDraw.Draw(img)
    
    draw.text((15, 10), title, font=TITLE_FONT, fill='black')
    
    table_x, table_y = 15, 40
    x = table_x + padding
    y = table_y + padding
    draw.rectangle([x, y, x + table_width, y + header_height], fill=HEADER_BG)
    
    col_names = ['cc姓名', '等级', '配额', 'GMV', '转化率', '分子', '分母', '配额规则']
    for col_name, col_w in zip(col_names, col_widths):
        draw.text((x + 3, y + 6), col_name, font=HEADER_FONT, fill=WHITE)
        x += col_w
    
    y += header_height
    for idx, row in df.iterrows():
        row_color = get_grade_color(row['等级'])
        draw.rectangle([table_x + padding, y, table_x + padding + table_width, y + row_height], fill=row_color)
        
        x = table_x + padding
        gmv = int(row['GMV']) if pd.notna(row['GMV']) else 0
        quota = int(row['配额']) if pd.notna(row['配额']) else 0
        rate = f"{row['转化率']:.1f}%" if pd.notna(row['转化率']) else "0%"
        molecule = int(row['分子']) if pd.notna(row['分子']) else 0
        denominator = int(row['分母']) if pd.notna(row['分母']) else 0
        quota_rule = str(row['配额规则']) if pd.notna(row['配额规则']) else ""
        if len(quota_rule) > 25:
            quota_rule = quota_rule[:25] + "..."
        
        values = [str(row['cc姓名'])[:5], str(row['等级']), str(quota), str(gmv), rate,
                  str(molecule), str(denominator), quota_rule]
        
        for val, col_w in zip(values, col_widths):
            draw.text((x + 3, y + 4), val, font=CELL_FONT, fill='black')
            x += col_w
        y += row_height
    
    draw.rectangle([table_x + padding, table_y + padding, 
                   table_x + padding + table_width, y], outline='gray', width=1)
    
    # Save with high compression
    img.save(output_path, 'PNG', optimize=True)
    print(f"Saved: {output_path}, size: {os.path.getsize(output_path)} bytes")

for sheet_name, df in df_dict.items():
    print(f"Processing: {sheet_name}")
    output_path = os.path.join(output_dir, f'{sheet_name}_small.png')
    draw_small_table(df, f'{sheet_name}', output_path)

print("Done!")
