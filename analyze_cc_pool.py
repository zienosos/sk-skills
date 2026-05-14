import pandas as pd
import sys
from datetime import datetime
sys.stdout.reconfigure(encoding='utf-8')

df = pd.read_excel(r'C:\Users\wangzengzeng\.openclaw\media\outbound\3293d1de-a9e4-4cd9-bf2e-58c8b0dcd911.xlsx')

print('='*80)
print('港澳CC02组 数据分析')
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

# 有首次体验课应到时间
has_first = df['首次体验课应到课时间'].notna()
# 有首次体验课出席时间
has_first_attend = df['首次体验课出席时间'].notna()
# 有最近体验课应到时间
has_last = df['最近一次体验课应到课时间'].notna()
# 有最近体验课出席时间
has_last_attend = df['最近一次体验课出席时间'].notna()

print(f'  有首次应到课时间: {has_first.sum()}条')
print(f'  有首次出席记录: {has_first_attend.sum()}条')
print(f'  有最近应到课时间: {has_last.sum()}条')
print(f'  有最近出席记录: {has_last_attend.sum()}条')

# 6. 未出席分析（应到但未出席）
no_show = df[
    (df['最近一次体验课应到课时间'].notna()) & 
    (df['最近一次体验课出席时间'].isna())
]
print(f'\n【未出席】: {len(no_show)}条')
if len(no_show) > 0:
    print('  未出席样本:')
    for i, row in no_show.head(5).iterrows():
        print(f'    ID {row["学员ID"]}: 应到{row["最近一次体验课应到课时间"]}, 跟进:{row["CC最后一次跟进记录"]}')

# 7. 约课但未转化
need_followup = df[
    (df['最近一次体验课出席时间'].notna()) & 
    (df['所在池'] == 'CC库')
]
print(f'\n【已上课但还在CC库】: {len(need_followup)}条')
if len(need_followup) > 0:
    print('  可再跟进样本:')
    for i, row in need_followup.head(10).iterrows():
        print(f'    ID {row["学员ID"]}, CC:{row["首发CC名称剔除总监"]}, 跟进:{row["CC最后一次跟进记录"]}')

# 8. 按跟进记录分类可追的单
print('\n【按跟进记录分类可追的单】')
for f in df['CC最后一次跟进记录'].unique():
    subset = df[
        (df['CC最后一次跟进记录'] == f) & 
        (df['最近一次体验课出席时间'].notna())
    ]
    if len(subset) > 0:
        print(f'  {f}: {len(subset)}条')

# 9. 进线时间分布
print('\n【进线时间分布（最近30天）】')
try:
    df['末次渠道更新时间_dt'] = pd.to_datetime(df['末次渠道更新时间'])
    now = pd.Timestamp.now()
    last_30_days = df[df['末次渠道更新时间_dt'] > (now - pd.Timedelta(days=30))]
    print(f'  最近30天进线: {len(last_30_days)}条')
except:
    print('  时间转换异常')

# 10. 转化漏斗分析
print('\n【转化漏斗分析】')
total = len(df)
has_tmk_distribute = df['分发类型'].notna().sum()
has_follow_record = df['CC最后一次跟进记录'].notna().sum()
has_first_class = df['首次体验课出席时间'].notna().sum()
has_last_class = df['最近一次体验课出席时间'].notna().sum()

print(f'  总数据: {total}')
print(f'  有TMK分发: {has_tmk_distribute}')
print(f'  有CC跟进记录: {has_follow_record}')
print(f'  有首次体验课出席: {has_first_class}')
print(f'  有最近体验课出席: {has_last_class}')
