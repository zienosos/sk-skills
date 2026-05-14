import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
from matplotlib import font_manager
import numpy as np
import os

# Find font
font_paths = [
    'C:/Windows/Fonts/msyh.ttc',  # Microsoft YaHei
    'C:/Windows/Fonts/simhei.ttf',  # SimHei
    'C:/Windows/Fonts/simsun.ttc',  # SimSun
]

font_found = None
for fp in font_paths:
    if os.path.exists(fp):
        font_found = fp
        print(f"Found font: {fp}")
        break

if not font_found:
    print("No Chinese font found!")
    exit()

# Read Excel
excel_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"
files = [f for f in os.listdir(excel_path) if f.endswith('.xlsx') and '港澳' in f]
df_dict = pd.read_excel(os.path.join(excel_path, files[0]), sheet_name=None)

output_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"

for sheet_name, df in df_dict.items():
    print(f"\nProcessing: {sheet_name}")
    
    # Select columns
    cols = ['cc姓名', 'cc所属TL组别', '等级', '配额', 'GMV', '转化率']
    df_show = df[cols].copy()
    
    # Convert 转化率 to percentage
    df_show['转化率'] = df_show['转化率'].apply(lambda x: f'{x:.2f}%' if pd.notna(x) else '')
    
    # Grade colors
    def get_color(grade):
        if str(grade) == 'S':
            return '#FFB347'
        elif str(grade) == 'A':
            return '#FFFF00'
        else:
            return '#FF6B6B'
    
    row_colors = [get_color(g) for g in df['等级']]
    
    # Create figure
    fig, ax = plt.subplots(figsize=(16, max(8, len(df_show) * 0.6 + 2)))
    ax.axis('off')
    
    # Table
    table = ax.table(
        cellText=df_show.values,
        colLabels=cols,
        cellLoc='center',
        loc='center',
        bbox=[0, 0, 1, 1]
    )
    
    # Style
    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1, 2.2)
    
    # Header
    for j, col in enumerate(cols):
        cell = table[(0, j)]
        cell.set_facecolor('#4A4A4A')
        cell.set_text_props(color='white', fontweight='bold')
    
    # Rows
    for i in range(len(df_show)):
        for j in range(len(cols)):
            cell = table[(i+1, j)]
            cell.set_facecolor(row_colors[i])
            cell.set_edgecolor('white')
    
    # Header edge
    for j in range(len(cols)):
        table[(0, j)].set_edgecolor('white')
    
    plt.title(f'{sheet_name} - 港澳CC配额报表', fontsize=16, fontweight='bold', pad=20, fontproperties=font_manager.FontProperties(fname=font_found))
    
    # Save
    output_path = os.path.join(output_dir, f'{sheet_name}_清晰图.png')
    plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white', format='png')
    plt.close()
    print(f"Saved: {output_path}")

print("\nDone!")
