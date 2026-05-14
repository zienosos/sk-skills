import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
import os

# Read Excel
excel_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"
files = [f for f in os.listdir(excel_path) if f.endswith('.xlsx')]
df_all = pd.read_excel(os.path.join(excel_path, files[0]), sheet_name=None)

for sheet_name, df in df_all.items():
    print(f"Processing sheet: {sheet_name}")
    
    # Create figure
    fig, ax = plt.subplots(figsize=(20, max(10, len(df) * 0.5 + 3)))
    ax.axis('off')
    
    # Table data
    columns = ['cc姓名', 'cc所属TL组别', '等级', '配额', 'GMV', '转化率']
    table_data = df[columns].values.tolist()
    
    # Colors for rows based on grade
    def get_row_color(grade):
        if grade == 'S':
            return '#FFB347'  # Orange
        elif grade == 'A':
            return '#FFFF00'  # Yellow
        else:
            return '#FF6B6B'  # Red
    
    row_colors = [get_row_color(str(row[2])) for row in table_data]
    
    # Create table
    table = ax.table(
        cellText=table_data,
        colLabels=columns,
        cellLoc='center',
        loc='center'
    )
    
    # Style
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 2)
    
    # Header style
    for i, col in enumerate(columns):
        cell = table[(0, i)]
        cell.set_facecolor('#4A4A4A')
        cell.set_text_props(color='white', fontweight='bold')
    
    # Row colors
    for row_idx in range(len(table_data)):
        for col_idx in range(len(columns)):
            cell = table[(row_idx + 1, col_idx)]
            cell.set_facecolor(row_colors[row_idx])
            
            # Format conversion rate
            if col_idx == 5:  # 转化率
                val = table_data[row_idx][col_idx]
                if isinstance(val, (int, float)):
                    if val > 1:
                        cell.set_text_props(text=f'{val/100:.2%}')
                    else:
                        cell.set_text_props(text=f'{val:.2%}')
    
    # Title
    plt.title(f'{sheet_name} - 港澳CC配额报表', fontsize=16, fontweight='bold', pad=20)
    
    # Save
    output_path = os.path.join(excel_path, f'{sheet_name}_chart.png')
    plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"Saved: {output_path}")

print("Done!")
