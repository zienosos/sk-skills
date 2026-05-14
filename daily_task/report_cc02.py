#!/usr/bin/env python3
"""
港澳CC02组分渠道汇报
讀取Excel → 分析數據 → 生成飛書文檔 → 發送釘釘群
"""
import sys, os, json, datetime, urllib.request, openpyxl
sys.stdout.reconfigure(encoding='utf-8')

# ====== 配置 ======
EXCEL_PATH = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'
WEBHOOK_URL = 'https://oapi.dingtalk.com/robot/send?access_token=f82e421d2a6c26e551b00bd54aff4a4049d0ba7b8b8f1415e45e47c7937e869b'
SHEET_NAME = '2026年5月'
TEAM = '02组'
MANAGER = '@陈嘉辉（Jason哥）'

def read_excel():
    """讀取Excel，識別渠道section"""
    wb = openpyxl.load_workbook(EXCEL_PATH, data_only=True)
    ws = wb[SHEET_NAME]
    
    # 找到02组數據區域
    rows = []
    for i, row in enumerate(ws.iter_rows(values_only=True)):
        rows.append((i, row))
    
    # 識別02组起始行
    start_row = None
    for i, row in rows:
        for cell in row:
            if cell and '02' in str(cell) and '组' in str(cell):
                start_row = i
                break
        if start_row:
            break
    
    print(f"找到{SHEET_NAME}，{TEAM}起始行: {start_row}")
    return rows, start_row

def parse_cc_data(rows, start_row):
    """解析CC個人數據"""
    data = []
    for i in range(start_row, min(start_row + 30, len(rows))):
        row_idx, row = rows[i]
        row_text = ' | '.join([str(c) for c in row if c])
        
        # CC名在第1列
        name = str(row[0]).strip() if row[0] else ''
        if not name or name in ['nan', 'None', '']:
            continue
        if '组' in name or '合计' in name or '汇总' in name:
            continue
        
        # 嘗試提取關鍵指標
        gmv = 0
        for c in row:
            try:
                v = float(str(c).replace(',','').replace(' ',''))
                if v > 1000:
                    gmv = v
                    break
            except:
                pass
        
        data.append({'name': name, 'gmv': gmv, 'row': row_text})
        print(f"  {name}: GMV={gmv}")
    
    return data

def build_message(cc_list):
    """構建釘釘消息"""
    today = datetime.datetime.now().strftime('%Y年%m月%d日 %H:%M')
    
    msg = f"""📊 港澳CC{TEAM}分渠道业绩报告
{today}

【{TEAM}】主管：{MANAGER}
"""
    for cc in sorted(cc_list, key=lambda x: x['gmv'], reverse=True):
        gmv_str = f"{cc['gmv']:,.0f}" if cc['gmv'] else '0'
        msg += f"• {cc['name']}：GMV {gmv_str}\n"
    
    msg += f"""
---
💬 如有数据问题请联系负责人确认"""
    return msg

def send_dingtalk(msg):
    payload = json.dumps({'msgtype': 'text', 'text': {'content': msg}}).encode('utf-8')
    req = urllib.request.Request(WEBHOOK_URL, data=payload,
        headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=10) as resp:
        result = json.loads(resp.read())
        print(f"钉钉发送结果: {result}")
        return result

def main():
    print(f"=== 港澳CC{TEAM}分渠道汇报 ===")
    rows, start_row = read_excel()
    if not start_row:
        print("[ERROR] 找不到數據")
        return
    
    cc_data = parse_cc_data(rows, start_row)
    if not cc_data:
        print("[WARNING] 未讀取到CC數據")
    
    msg = build_message(cc_data)
    print("\n========== 消息內容 ==========")
    print(msg)
    
    confirm = input("\n確認發送至02組群？(y/n): ").strip().lower()
    if confirm == 'y':
        result = send_dingtalk(msg)
        if result.get('errcode') == 0:
            print("✓ 發送成功")
        else:
            print(f"✗ 發送失敗: {result}")
    else:
        print("已取消")

if __name__ == '__main__':
    main()
