import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

df = pd.read_excel(r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\通话录音分析_已填写.xlsx')

print("验证前3行数据：\n")
for i, row in df.head(3).iterrows():
    print(f"--- ID {row['学员ID']} (CC: {row['CC']}) ---")
    print(f"客户想提升什么: {str(row['客户想提升什么'])[:50]}...")
    print(f"报名原因: {str(row['报名原因'])[:50]}...")
    print(f"整体录音分析优劣势: {str(row['整体录音分析优劣势'])[:80]}...")
    print()
