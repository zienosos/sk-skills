"""
每日定时任务：港澳CC配额报表
- 10:30 自动执行
- 下载邮件、解压、处理数据、生成图片
- 发送到钉钉群
"""
from PIL import Image, ImageDraw, ImageFont
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import os
import sys
import imaplib
import email
from email.header import decode_header
import zipfile
import datetime
import shutil
import subprocess

# ===== 配置 =====
WORK_DIR = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task"
ATTACHMENTS_DIR = os.path.join(WORK_DIR, "attachments")
EXTRACTED_DIR = os.path.join(ATTACHMENTS_DIR, "extracted")
OUTPUT_DIR = os.path.join(WORK_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(ATTACHMENTS_DIR, exist_ok=True)
os.makedirs(EXTRACTED_DIR, exist_ok=True)

# 钉钉配置
DINGTALK_WEBHOOK = "https://oapi.dingtalk.com/robot/send?access_token=592d6fb54a8d0f9499694e5e2c1d5403b22266a3df4e97d11e604b15114e3eb2"
DINGTALK_GROUP = "港澳4月马到成功"

# 邮件配置
EMAIL_HOST = "imap.exmail.qq.com"
EMAIL_USER = "wangzengzeng@hltn.com"
EMAIL_PASS = "Zien502366908"

# ===== 字体 =====
FONT_PATH = 'C:/Windows/Fonts/msyh.ttc'
TITLE_FONT = ImageFont.truetype(FONT_PATH, 18)
HEADER_FONT = ImageFont.truetype(FONT_PATH, 11)
CELL_FONT = ImageFont.truetype(FONT_PATH, 10)

# ===== 颜色 =====
HEADER_BG = (74, 74, 74)
S_COLOR = (255, 179, 71)
A_COLOR = (255, 255, 0)
D_COLOR = (255, 107, 107)
C_COLOR = (255, 200, 200)
B_COLOR = (255, 180, 180)
WHITE = (255, 255, 255)

def get_grade_color(grade):
    grade = str(grade).strip()
    if grade == 'S': return S_COLOR
    elif grade == 'A': return A_COLOR
    elif grade == 'B': return B_COLOR
    elif grade == 'C': return C_COLOR
    else: return D_COLOR

def decode_rfc2047_filename(encoded_filename):
    if encoded_filename.startswith('=?'):
        try:
            decoded_parts = decode_header(encoded_filename)
            for part, encoding in decoded_parts:
                if isinstance(part, bytes):
                    if encoding:
                        return part.decode(encoding)
                    return part.decode('utf-8', errors='ignore')
        except: pass
    return encoded_filename

def download_email():
    """下载最新邮件的ZIP附件"""
    print("[1/6] 连接邮件...")
    try:
        mail = imaplib.IMAP4_SSL(EMAIL_HOST)
        mail.login(EMAIL_USER, EMAIL_PASS)
        mail.select("inbox")
        
        status, messages = mail.search(None, 'ALL')
        email_ids = messages[0].split()
        
        # 找最新匹配邮件
        for email_id in reversed(email_ids):
            status, msg_data = mail.fetch(email_id, '(RFC822)')
            raw_email = msg_data[0][1]
            msg = email.message_from_bytes(raw_email)
            subject, encoding = decode_header(msg["Subject"])[0]
            if isinstance(subject, bytes):
                subject = subject.decode('utf-8', errors='ignore')
            if '分渠道配额策略' in subject:
                print(f"找到: {subject}")
                
                # 下载ZIP
                for part in msg.walk():
                    if part.get_content_type() == 'application/zip':
                        filename = decode_rfc2047_filename(part.get_filename())
                        zip_path = os.path.join(ATTACHMENTS_DIR, filename)
                        with open(zip_path, 'wb') as f:
                            f.write(part.get_payload(decode=True))
                        
                        # 解压
                        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                            zip_ref.extractall(EXTRACTED_DIR)
                        print(f"解压完成")
                        
                        mail.logout()
                        return True
        
        mail.logout()
    except Exception as e:
        print(f"邮件下载失败: {e}")
    return False

def find_excel():
    for f in os.listdir(EXTRACTED_DIR):
        if f.endswith('.xlsx'):
            return os.path.join(EXTRACTED_DIR, f)
    return None

def generate_images():
    """生成两张图片"""
    print("[2/6] 读取数据...")
    excel_path = find_excel()
    if not excel_path:
        print("Excel not found!")
        return False
    
    df = pd.read_excel(excel_path)
    
    # 筛选
    hk_df = df[(df['cc所属TL组别'] == '港澳CC02组') | (df['cc所属TL组别'] == '港澳CC03组')]
    
    # 筛选并按转化率降序排序
    overseas_df = hk_df[hk_df['配额规则'].str.contains('【港澳-港澳CC组】海外投放主投_FB谷歌_例子转化率', na=False)].sort_values('转化率', ascending=False)
    kol_df = hk_df[hk_df['配额规则'].str.contains('【港澳_港澳CC01组】KOL_例子转化率', na=False)].sort_values('转化率', ascending=False)
    
    sheets = {
        '海外投放': overseas_df,
        'KOL': kol_df
    }
    
    print(f"海外投放: {len(sheets['海外投放'])} rows, KOL: {len(sheets['KOL'])} rows")
    
    # 生成图片
    print("[3/6] 生成图片...")
    for sheet_name, sheet_df in sheets.items():
        output_path = os.path.join(OUTPUT_DIR, f'{sheet_name}_final.png')
        draw_table(sheet_df, f'{sheet_name} - 港澳CC配额报表', output_path)
    
    return True

def draw_table(df, title, output_path):
    cols = ['cc姓名', '等级', '配额', 'GMV', '转化率', '分子', '分母', '配额规则']
    col_widths = [70, 40, 40, 70, 60, 50, 50, 280]
    row_height = 28
    header_height = 32
    padding = 3
    
    table_width = sum(col_widths) + padding * 2
    table_height = header_height + row_height * len(df) + padding * 2
    img_width = table_width + 40
    img_height = table_height + 70
    
    img = Image.new('RGB', (img_width, img_height), 'white')
    draw = ImageDraw.Draw(img)
    
    # Title
    draw.text((20, 15), title, font=TITLE_FONT, fill='black')
    
    # Header
    table_x, table_y = 20, 55
    x = table_x + padding
    y = table_y + padding
    draw.rectangle([x, y, x + table_width, y + header_height], fill=HEADER_BG)
    
    col_names = ['cc姓名', '等级', '配额', 'GMV', '转化率', '分子', '分母', '配额规则']
    for col_name, col_w in zip(col_names, col_widths):
        draw.text((x + 5, y + 8), col_name, font=HEADER_FONT, fill=WHITE)
        x += col_w
    
    # Rows
    y += header_height
    for idx, row in df.iterrows():
        row_color = get_grade_color(row['等级'])
        draw.rectangle([table_x + padding, y, table_x + padding + table_width, y + row_height], fill=row_color)
        
        x = table_x + padding
        gmv = int(row['GMV']) if pd.notna(row['GMV']) else 0
        quota = int(row['配额']) if pd.notna(row['配额']) else 0
        rate = f"{row['转化率']:.2f}%" if pd.notna(row['转化率']) else "0.00%"
        molecule = int(row['分子']) if pd.notna(row['分子']) else 0
        denominator = int(row['分母']) if pd.notna(row['分母']) else 0
        quota_rule = str(row['配额规则']) if pd.notna(row['配额规则']) else ""
        if len(quota_rule) > 35:
            quota_rule = quota_rule[:35] + "..."
        
        values = [str(row['cc姓名'])[:6], str(row['等级']), str(quota), str(gmv), rate,
                  str(molecule), str(denominator), quota_rule]
        
        for val, col_w in zip(values, col_widths):
            draw.text((x + 5, y + 6), val, font=CELL_FONT, fill='black')
            x += col_w
        y += row_height
    
    draw.rectangle([table_x + padding, table_y + padding, 
                   table_x + padding + table_width, y], outline='gray', width=1)
    
    img.save(output_path, 'PNG')
    print(f"保存: {output_path}")

def send_dingtalk():
    """发送到钉钉群"""
    print("[4/6] 发送钉钉...")
    
    overseas_img = os.path.join(OUTPUT_DIR, '海外投放_final.png')
    kol_img = os.path.join(OUTPUT_DIR, 'KOL_final.png')
    
    # 发送文字消息
    msg = "两位主管大人，这是今天的例子等级表。"
    
    import json
    import urllib.request
    
    # 先发文字
    data = {
        "msgtype": "text",
        "text": {"content": msg}
    }
    req = urllib.request.Request(
        DINGTALK_WEBHOOK,
        data=json.dumps(data).encode('utf-8'),
        headers={'Content-Type': 'application/json'}
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            result = json.loads(response.read().decode('utf-8'))
            if result.get('errcode') == 0:
                print("文字消息发送成功")
    except Exception as e:
        print(f"发送失败: {e}")
    
    # 发送图片
    for img_path in [overseas_img, kol_img]:
        if os.path.exists(img_path):
            import base64
            with open(img_path, 'rb') as f:
                img_data = base64.b64encode(f.read()).decode('utf-8')
            
            data = {
                "msgtype": "image",
                "image": {"base64": img_data, "md5": "TODO"}
            }
            req = urllib.request.Request(
                DINGTALK_WEBHOOK,
                data=json.dumps(data).encode('utf-8'),
                headers={'Content-Type': 'application/json'}
            )
            try:
                with urllib.request.urlopen(req, timeout=30) as response:
                    result = json.loads(response.read().decode('utf-8'))
                    if result.get('errcode') == 0:
                        print(f"图片发送成功: {os.path.basename(img_path)}")
            except Exception as e:
                print(f"图片发送失败: {e}")

def main():
    print("="*50)
    print("每日定时任务开始")
    print(f"时间: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*50)
    
    if download_email():
        if generate_images():
            send_dingtalk()
    
    print("任务完成")

if __name__ == "__main__":
    main()
