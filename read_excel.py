import pandas as pd
import sys

# 设置编码
sys.stdout.reconfigure(encoding='utf-8')

df = pd.read_excel(r'C:\Users\wangzengzeng\.openclaw\media\outbound\05c7c51b-39a3-41cc-8580-b0eb3b447293.xlsx')

# 手动映射列
col_names = ['col0', '课包', '课时包名称', '课包价格', '上课形式', '普通课时', '赠课课时', '总课时', 'col8', 'col9', 'col10', 'col11', 'col12', 'col13', '课程资源', '每周上课', '有效期', '请假次数', '休学时间']
df.columns = col_names

# 找到4388和5888
for _, row in df.iterrows():
    price = row['课包价格']
    if price in [4388, 5888]:
        print('====================================')
        print(f'课包价格: {price}')
        print(f"课包: {row['课包']}")
        print(f"有效期: {row['有效期']} 个月")
        print(f"请假次数: {row['请假次数']} 次/学期")
        print('====================================')
        print()
