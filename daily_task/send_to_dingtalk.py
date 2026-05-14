"""
港澳CC每日业绩汇报发送脚本
每次运行前必须检查 Excel 是否已更新，重新读取数据
"""
import pandas as pd, sys, os, json, datetime, urllib.request

sys.stdout.reconfigure(encoding='utf-8')

EXCEL_PATH = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'
CACHE_FILE = r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\report_cache.json'
WEBHOOK_URL = 'https://oapi.dingtalk.com/robot/send?access_token=93b759980ae566ac2131777f6de2b50441a9ab122dfcbe3801588ab0538b8c4c'

def load_cache():
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {'excel_mtime': None, 'data': None}

def save_cache(excel_mtime, data):
    with open(CACHE_FILE, 'w', encoding='utf-8') as f:
        json.dump({'excel_mtime': excel_mtime, 'data': data}, f, ensure_ascii=False)

def read_excel_data():
    """读取2026年5月sheet的数据"""
    df = pd.read_excel(EXCEL_PATH, sheet_name='2026年5月', header=11)
    # df.iloc[0]=标题行, df.iloc[1]=列名行, df.iloc[2+]=数据
    col_names = df.iloc[1].tolist()
    data_df = df.iloc[2:].copy()
    data_df.columns = col_names
    
    rows = []
    for _, r in data_df.iterrows():
        name = str(r.get('CC ', '')).strip()
        if not name or name in ['nan','NaN','None','']:
            continue
        # 跳過合計行
        if name in ['18人','合计','合計']:
            continue
        grp = str(r.get('组别', '')).strip()
        vol_t = int(r.get('当月单量目标', 0) or 0)
        vol_c = int(r.get('当前单量', 0) or 0)
        vol_r = float(r.get('当月单量达成率', 0) or 0)
        gmv_t = int(r.get('当月GMV目标', 0) or 0)
        gmv_c = int(r.get('当月GMV', 0) or 0)
        gmv_r = float(r.get('当月GMV达成率', 0) or 0)
        asp = float(r.get('ASP', 0) or 0)
        rows.append({
            'name': name, 'group': grp,
            'vol_t': vol_t, 'vol_c': vol_c, 'vol_r': vol_r,
            'gmv_t': gmv_t, 'gmv_c': gmv_c, 'gmv_r': gmv_r,
            'asp': asp
        })
        print(f"  Read: {name}({grp}) 单量{vol_c}/{vol_t}={vol_r:.1%} GMV{gmv_c:,}/{gmv_t:,}={gmv_r:.1%}")
    return rows

def send_dingtalk(msg):
    payload = json.dumps({'msgtype': 'text', 'text': {'content': msg}}).encode('utf-8')
    req = urllib.request.Request(WEBHOOK_URL, data=payload,
        headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())

def build_report(data):
    # 只計算真實CC，不計算合計行
    real_cc = [d for d in data if d['name'] not in ['18人','合计','合計']]
    total_vol_c = sum(d['vol_c'] for d in real_cc)
    total_vol_t = sum(d['vol_t'] for d in real_cc)
    total_gmv_c = sum(d['gmv_c'] for d in real_cc)
    total_gmv_t = sum(d['gmv_t'] for d in real_cc)
    
    msg = f"""📊 港澳CC每日业绩播报
⏰ {datetime.datetime.now().strftime('%Y年%m月%d日 %H:%M')}

【当月累计】
02组+03组合计：{total_vol_c}/{total_vol_t}单={total_vol_c/total_vol_t:.1%} | GMV {total_gmv_c:,}/{total_gmv_t:,}={total_gmv_c/total_gmv_t:.1%}

【02组排名】
"""
    g2 = sorted([d for d in data if d['group'] == '02组'], key=lambda x: x['vol_r'], reverse=True)
    for i, d in enumerate(g2, 1):
        msg += f"  {i}. {d['name']} {d['vol_c']}/{d['vol_t']}={d['vol_r']:.1%} | GMV {d['gmv_c']:,}/{d['gmv_t']:,}={d['gmv_r']:.1%}\n"
    
    msg += """【03组排名】
"""
    g3 = sorted([d for d in data if d['group'] == '03组'], key=lambda x: x['vol_r'], reverse=True)
    for i, d in enumerate(g3, 1):
        msg += f"  {i}. {d['name']} {d['vol_c']}/{d['vol_t']}={d['vol_r']:.1%} | GMV {d['gmv_c']:,}/{d['gmv_t']:,}={d['gmv_r']:.1%}\n"
    
    msg += """
⚠️ 落后提醒（达成率<30%）：
"""
    low = sorted([d for d in real_cc if d['vol_r'] < 0.3], key=lambda x: x['vol_r'])
    for d in low:
        msg += f"  {d['name']}({d['group']}) {d['vol_r']:.1%} | 差{d['vol_t']-d['vol_c']}單\n"
    
    msg += """
📌 @周春华(吉柚) @陈嘉辉 记得今日要转移！
"""
    return msg

def main():
    cache = load_cache()
    current_mtime = os.path.getmtime(EXCEL_PATH)
    cache_mtime = cache.get('excel_mtime')
    
    print(f'Excel mtime: {datetime.datetime.fromtimestamp(current_mtime)}')
    print(f'Cache mtime: {cache_mtime}')
    
    # Compare as floats with tolerance
    import math
    if cache_mtime is None or abs(float(current_mtime) - float(cache_mtime)) > 0.001:
        print('Excel已更新（或缓存为空），重新读取...')
        data = read_excel_data()
        if data:
            save_cache(str(current_mtime), data)
            print(f'读取到{len(data)}条数据，已更新缓存')
        else:
            print('WARNING: 读取到0条数据！')
    else:
        print('Excel未更新，使用缓存数据')
        data = cache.get('data')
        if not data:
            print('缓存为空，重新读取...')
            data = read_excel_data()
            if data:
                save_cache(str(current_mtime), data)
    
    if data:
        msg = build_report(data)
        print('========== 发送消息 ==========')
        print(msg)
        # result = send_dingtalk(msg)
        # print(f'发送结果: {result}')

if __name__ == '__main__':
    main()
