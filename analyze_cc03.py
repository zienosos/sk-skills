import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

df = pd.read_excel(r'C:\Users\wangzengzeng\.openclaw\media\outbound\d166c706-5503-4eaf-a503-f1383d3aac61.xlsx')

print('='*80)
print('港澳CC03组 数据分析')
print('='*80)

# 1. 基本统计
print(f'\n总数据: {len(df)} 条')

# 2. CC分布
print('\n【CC分布】')
cc_counts = df['首发CC名称剔除总监'].value_counts()
for cc, count in cc_counts.items():
    print(f'  {cc}: {count}条')

# 3. 最后跟进记录分布
print('\n【CC最后一次跟进记录分布】')
followup_counts = df['CC最后一次跟进记录'].value_counts()
for f, count in followup_counts.items():
    print(f'  {f}: {count}条')

# 4. 所在池分布
print('\n【所在池分布】')
pool_counts = df['所在池'].value_counts()
for p, count in pool_counts.items():
    print(f'  {p}: {count}条')

# 5. 体验课出席情况分析
print('\n【体验课出席情况分析】')
has_first_attend = df['首次体验课出席时间'].notna().sum()
has_last_attend = df['最近一次体验课出席时间'].notna().sum()
print(f'  有首次出席记录: {has_first_attend}条')
print(f'  有最近出席记录: {has_last_attend}条')

# 6. 未出席分析
no_show = df[
    (df['最近一次体验课应到课时间'].notna()) & 
    (df['最近一次体验课出席时间'].isna())
]
print(f'\n【未出席】: {len(no_show)}条')

# 7. 已上课但还在CC库（可追）
has_class = df['最近一次体验课出席时间'].notna()
in_cc_pool = df['所在池'] == 'CC库'
recoverable = df[has_class & in_cc_pool].copy()
print(f'\n【可追总数】: {len(recoverable)}条')

# 8. 转化漏斗
print('\n【转化漏斗分析】')
total = len(df)
has_tmk = df['分发类型'].notna().sum()
has_follow = df['CC最后一次跟进记录'].notna().sum()
print(f'  总数据: {total}')
print(f'  有TMK分发: {has_tmk}')
print(f'  有CC跟进记录: {has_follow}')
print(f'  有最近体验课出席: {has_last_attend}')

# 9. 按跟进状态分类
print('\n【按跟进状态详细分类】')

# 高价值：兴趣/考虑中/价格敏感
high_value_keywords = ['兴趣', '考虑', '优惠', '价格', '贵', '预算', '聊', '约', '二约', '改约', '转账', '汇款', '汇款']
high_value = recoverable[recoverable['CC最后一次跟进记录'].str.contains('|'.join(high_value_keywords), na=False, case=False)]
print(f'  高价值可追(兴趣/考虑/价格): {len(high_value)}条')

# 中价值：在忙/改时间/发资料
medium_value_keywords = ['忙', '资料', '发', '在忙', '等', '先', '商量', '问问', '问下']
medium_value = recoverable[recoverable['CC最后一次跟进记录'].str.contains('|'.join(medium_value_keywords), na=False, case=False)]
print(f'  中价值可追(忙/等/资料): {len(medium_value)}条')

# 低价值：未接/不接
low_value_keywords = ['未接', '不接', '没接', '不回复', '不回了', '没回', '挂', '拒绝', '取消', '不要', '不需要', '不考虑']
low_value = recoverable[recoverable['CC最后一次跟进记录'].str.contains('|'.join(low_value_keywords), na=False, case=False)]
print(f'  低价值可追(未接/拒绝): {len(low_value)}条')

# 输出所有可追名单
print('\n' + '='*80)
print('完整可追名单（按价值分类）')
print('='*80)

# 高价值名单
if len(high_value) > 0:
    print('\n【高价值名单】')
    for i, row in high_value.iterrows():
        print(f"  ID:{row['学员ID']} | CC:{row['首发CC名称剔除总监']} | {row['CC最后一次跟进记录']}")

# 中价值名单  
if len(medium_value) > 0:
    print('\n【中价值名单】')
    for i, row in medium_value.iterrows():
        print(f"  ID:{row['学员ID']} | CC:{row['首发CC名称剔除总监']} | {row['CC最后一次跟进记录']}")

# 低价值名单
if len(low_value) > 0:
    print('\n【低价值名单（未接/拒绝）】')
    for i, row in low_value.iterrows():
        print(f"  ID:{row['学员ID']} | CC:{row['首发CC名称剔除总监']} | {row['CC最后一次跟进记录']}")
