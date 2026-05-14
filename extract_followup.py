import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

df = pd.read_excel(r'C:\Users\wangzengzeng\.openclaw\media\outbound\3293d1de-a9e4-4cd9-bf2e-58c8b0dcd911.xlsx')

# 筛选：已上课（最近体验课出席）但还在CC库
has_class = df['最近一次体验课出席时间'].notna()
in_cc_pool = df['所在池'] == 'CC库'

recoverable = df[has_class & in_cc_pool].copy()

print(f"可追总数: {len(recoverable)}")
print("\n=== 完整可追名单 ===")

for i, row in recoverable.iterrows():
    print(f"\n【ID: {row['学员ID']}】")
    print(f"  CC: {row['首发CC名称剔除总监']}")
    print(f"  渠道: {row['末次渠道名称']}")
    print(f"  跟进记录: {row['CC最后一次跟进记录']}")
