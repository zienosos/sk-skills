from PIL import Image, ImageDraw, ImageFont
import pandas as pd
import os

excel_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"
files = [f for f in os.listdir(excel_path) if f.endswith('.xlsx') and '港澳' in f]
df_dict = pd.read_excel(os.path.join(excel_path, files[0]), sheet_name=None)

output_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink"

FONT_PATH = 'C:/Windows/Fonts/msyh.ttc'
TITLE_FONT = ImageFont.truetype(FONT_PATH, 20)
HEADER_FONT = ImageFont.truetype(FONT_PATH, 14)
CELL_FONT = ImageFont.truetype(FONT_PATH, 12)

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

def draw_table(df, title, output_path):
    df = df.sort_values('转化率', ascending=False)
    col_widths = [90, 50, 50, 90, 80, 60, 60, 350]
    row_height = 35
    header_height = 40
    padding = 5
    
    table_width = sum(col_widths) + padding * 2
    table_height = header_height + row_height * len(df) + padding * 2
    img_width = table_width + 40
    img_height = table_height + 80
    
    img = Image.new('RGB', (img_width, img_height), 'white')
    draw = ImageDraw.Draw(img)
    
    draw.text((20, 20), title, font=TITLE_FONT, fill='black')
    
    table_x, table_y = 20, 60
    x = table_x + padding
    y = table_y + padding
    draw.rectangle([x, y, x + table_width, y + header_height], fill=HEADER_BG)
    
    col_names = ['cc姓名', '等级', '配额', 'GMV', '转化率', '分子', '分母', '配额规则']
    for col_name, col_w in zip(col_names, col_widths):
        draw.text((x + 5, y + 10), col_name, font=HEADER_FONT, fill=WHITE)
        x += col_w
    
    y += header_height
    for idx, row in df.iterrows():
        row_color = get_grade_color(row['等级'])
        draw.rectangle([table_x + padding, y, table_x + padding + table_width, y + row_height], fill=row_color)
        
        x = table_x + padding
        gmv = int(row['GMV']) if pd.notna(row['GMV']) else 0
        quota = int(row['配额']) if pd.notna(row['配额']) else 0
        rate = f"{row['转化率']:.2f}%" if pd.notna(row['转化率']) else "0%"
        molecule = int(row['分子']) if pd.notna(row['分子']) else 0
        denominator = int(row['分母']) if pd.notna(row['分母']) else 0
        quota_rule = str(row['配额规则']) if pd.notna(row['配额规则']) else ""
        if len(quota_rule) > 45:
            quota_rule = quota_rule[:45] + "..."
        
        values = [str(row['cc姓名'])[:8], str(row['等级']), str(quota), str(gmv), rate,
                  str(molecule), str(denominator), quota_rule]
        
        for val, col_w in zip(values, col_widths):
            draw.text((x + 5, y + 8), val, font=CELL_FONT, fill='black')
            x += col_w
        y += row_height
    
    draw.rectangle([table_x + padding, table_y + padding, 
                   table_x + padding + table_width, y], outline='gray', width=1)
    
    img.save(output_path, 'PNG', quality=95)
    print(f"Saved: {output_path}")

for sheet_name, df in df_dict.items():
    print(f"Processing: {sheet_name}")
    output_path = os.path.join(output_dir, f'{sheet_name}_HD.png')
    draw_table(df, f'{sheet_name} - 港澳CC配额报表', output_path)

print("Done!")
