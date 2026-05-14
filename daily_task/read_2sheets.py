import pandas as pd, sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'

print('=== Sheet1(3) 完整数据 ===')
df3 = pd.read_excel(f, sheet_name='Sheet1 (3)', header=1, nrows=15)
for _, row in df3.iterrows():
    if pd.notna(row['姓名']) and str(row['姓名']) not in ['NaN']:
        name = str(row['姓名'])[:6]
        target_vol = row.get('当月单量目标', None)
        curr_vol = row.get('当前单量', None)
        target_gmv = row.get('当月GMV目标', None)
        curr_gmv = row.get('当月GMV', None)
        vol_rate = row.get('当月单量达成率', None) or (curr_vol/target_vol if target_vol and curr_vol else None)
        gmv_rate = row.get('当月GMV达成率', None) or (curr_gmv/target_gmv if target_gmv and curr_gmv else None)
        print(f'{name}: 单量{curr_vol}/{target_vol}={vol_rate:.1%} | GMV{curr_gmv}/{target_gmv}={gmv_rate:.1%}')

print('\n=== Sheet1(4) 完整数据 ===')
df4 = pd.read_excel(f, sheet_name='Sheet1 (4)', header=1, nrows=15)
for _, row in df4.iterrows():
    if pd.notna(row['姓名']) and str(row['姓名']) not in ['NaN']:
        name = str(row['姓名'])[:6]
        target_vol = row.get('当月单量目标', None)
        curr_vol = row.get('当前单量', None)
        target_gmv = row.get('当月GMV目标', None)
        curr_gmv = row.get('当月GMV', None)
        vol_rate = row.get('当月单量达成率', None) or (curr_vol/target_vol if target_vol and curr_vol else None)
        gmv_rate = row.get('当月GMV达成率', None) or (curr_gmv/target_gmv if target_gmv and curr_gmv else None)
        print(f'{name}: 单量{curr_vol}/{target_vol}={vol_rate:.1%} | GMV{curr_gmv}/{target_gmv}={gmv_rate:.1%}')
