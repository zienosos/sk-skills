import pandas as pd
import sys

sys.stdout.reconfigure(encoding='utf-8')

df = pd.read_excel(r'C:\Users\wangzengzeng\.openclaw\media\outbound\05c7c51b-39a3-41cc-8580-b0eb3b447293.xlsx')

# 手动映射列
col_names = ['col0', '课包', '课时包名称', '课包价格', '上课形式', '普通课时', '赠课课时', '总课时', '打卡课时', 'col9', 'col10', 'col11', 'col12', 'col13', '课程资源', '每周上课', '有效期', '请假次数', '休学时间']
df.columns = col_names

# 找到5888
row_5888 = df[df['课包价格'] == 5888].iloc[0]
print(f"5888课包打卡次数: {row_5888['打卡课时']} 次")
