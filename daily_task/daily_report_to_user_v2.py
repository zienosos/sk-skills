"""
每日定时任务：港澳CC配额报表
- 10:30 自动执行
- 下载邮件、生成图片
- 发送到你的钉钉
"""
from PIL import Image, ImageDraw, ImageFont
import pandas as pd
import os
import imaplib
import email
from email.header import decode_header
import zipfile
import datetime
import urllib.request
import json
import base64

WORK_DIR = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task"
ATTACHMENTS_DIR = os.path.join(WORK_DIR, "attachments")
EXTRACTED_DIR = os.path.join(ATTACHMENTS_DIR, "extracted")
OUTPUT_DIR = os.path.join(WORK_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(ATTACHMENTS_DIR, exist_ok=True)
os.makedirs(EXTRACTED_DIR, exist_ok=True)

EMAIL_HOST = "imap.exmail.qq.com"
EMAIL_USER = "wangzengzeng@hltn.com"
EMAIL_PASS = "Zien502366908"

DINGTALK_WEBHOOK = "https://oapi.dingtalk.com/robot/send?access_token=592d6fb54a8d0f9499694e5e2c1d5403b22266a3df4e97d11e604b15114e3eb2"

FONT_PATH = 'C:/Windows/Fonts/msyh.ttc'
TITLE_FONT = ImageFont.truetype(FONT_PATH, 12)
HEADER_FONT = ImageFont.truetype(FONT_PATH, 8)
CELL_FONT = ImageFont.truetype(FONT_PATH, 7)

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
                    if encoding: return part.decode(encoding)
                    return part.decode('utf-8', errors='ignore')
        except: pass
    return encoded_filename

def download_email():
    print("[1/4] Connecting to email...")
    try:
        mail = imaplib.IMAP4_SSL(EMAIL_HOST)
        mail.login(EMAIL_USER, EMAIL_PASS)
        mail.select("inbox")
        
        status, messages = mail.search(None, 'ALL')
        email_ids = messages[0].split()
        
        for email_id in reversed(email_ids):
            status, msg_data = mail.fetch(email_id, '(RFC822)')
            raw_email = msg_data[0][1]
            msg = email.message_from_bytes(raw_email)
            subject, encoding = decode_header(msg["Subject"])[0]
            if isinstance(subject, bytes):
                subject = subject.decode('utf-8', errors='ignore')
            if '分渠道配额策略' in subject:
                print(f"Found: {subject}")
                
                for part in msg.walk():
                    if part.get_content_type() == 'application/zip':
                        filename = decode_rfc2047_filename(part.get_filename())
                        zip_path = os.path.join(ATTACHMENTS_DIR, filename)
                        with open(zip_path, 'wb') as f:
                            f.write(part.get_payload(decode=True))
                        
                        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                            zip_ref.extractall(EXTRACTED_DIR)
                        print(f"Extracted!")
                        
                        mail.logout()
                        return True
        
        mail.logout()
    except Exception as e:
        print(f"Email error: {e}")
    return False

def find_excel():
    for f in os.listdir(EXTRACTED_DIR):
        if f.endswith('.xlsx'):
            return os.path.join(EXTRACTED_DIR, f)
    return None

def generate_images():
    print("[2/4] Reading data...")
    excel_path = find_excel()
    if not excel_path:
        print("Excel not found!")
        return False
    
    df = pd.read_excel(excel_path)
    hk_df = df[(df['cc所属TL组别'] == '港澳CC02组') | (df['cc所属TL组别'] == '港澳CC03组')]
    
    overseas_df = hk_df[hk_df['配额规则'].str.contains('【港澳-港澳CC组】海外投放主投_FB谷歌_例子转化率', na=False)].sort_values('转化率', ascending=False)
    kol_df = hk_df[hk_df['配额规则'].str.contains('【港澳_港澳CC01组】KOL_例子转化率', na=False)].sort_values('转化率', ascending=False)
    
    print(f"Overseas: {len(overseas_df)} rows, KOL: {len(kol_df)} rows")
    
    print("[3/4] Generating images...")
    draw_table(overseas_df, '海外投放', os.path.join(OUTPUT_DIR, 'overseas_final.jpg'))
    draw_table(kol_df, 'KOL', os.path.join(OUTPUT_DIR, 'kol_final.jpg'))
    
    return True

def draw_table(df, title, output_path):
    col_widths = [45, 28, 28, 45, 40, 30, 30]
    row_height = 16
    header_height = 20
    padding = 2
    
    table_width = sum(col_widths) + padding * 2
    table_height = header_height + row_height * len(df) + padding * 2
    img_width = table_width + 20
    img_height = table_height + 40
    
    img = Image.new('RGB', (img_width, img_height), 'white')
    draw = ImageDraw.Draw(img)
    
    draw.text((10, 8), title, font=TITLE_FONT, fill='black')
    
    table_x, table_y = 10, 32
    x = table_x + padding
    y = table_y + padding
    draw.rectangle([x, y, x + table_width, y + header_height], fill=HEADER_BG)
    
    col_names = ['cc', 'Grade', 'Quota', 'GMV', 'Rate', 'Num', 'Den']
    for col_name, col_w in zip(col_names, col_widths):
        draw.text((x + 2, y + 4), col_name, font=HEADER_FONT, fill=WHITE)
        x += col_w
    
    y += header_height
    for idx, row in df.iterrows():
        row_color = get_grade_color(row['等级'])
        draw.rectangle([table_x + padding, y, table_x + padding + table_width, y + row_height], fill=row_color)
        
        x = table_x + padding
        gmv = int(row['GMV']) if pd.notna(row['GMV']) else 0
        quota = int(row['配额']) if pd.notna(row['配额']) else 0
        rate = f"{row['转化率']:.1f}%" if pd.notna(row['转化率']) else "0%"
        molecule = int(row['分子']) if pd.notna(row['分子']) else 0
        denominator = int(row['分母']) if pd.notna(row['分母']) else 0
        
        values = [str(row['cc姓名'])[:4], str(row['等级']), str(quota), str(gmv), rate,
                  str(molecule), str(denominator)]
        
        for val, col_w in zip(values, col_widths):
            draw.text((x + 2, y + 2), val, font=CELL_FONT, fill='black')
            x += col_w
        y += row_height
    
    draw.rectangle([table_x + padding, table_y + padding, 
                   table_x + padding + table_width, y], outline='gray', width=1)
    
    img.save(output_path, 'JPEG', quality=70, optimize=True)
    print(f"Saved: {output_path}")

def send_to_user():
    print("[4/4] Sending to DingTalk...")
    
    # Send text first
    text_data = {
        "msgtype": "text",
        "text": {"content": "两位主管大人，这是今天的例子等级表。"}
    }
    req = urllib.request.Request(
        DINGTALK_WEBHOOK,
        data=json.dumps(text_data).encode('utf-8'),
        headers={'Content-Type': 'application/json'}
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            result = json.loads(resp.read().decode('utf-8'))
            if result.get('errcode') == 0:
                print("Text sent successfully")
    except Exception as e:
        print(f"Text send error: {e}")
    
    # Send images via link format
    for name, filename in [("海外投放", 'overseas_final.jpg'), ("KOL", 'kol_final.jpg')]:
        img_path = os.path.join(OUTPUT_DIR, filename)
        if os.path.exists(img_path):
            with open(img_path, 'rb') as f:
                img_base64 = base64.b64encode(f.read()).decode('utf-8')
            
            link_data = {
                "msgtype": "link",
                "link": {
                    "text": f"{name}例子等级表",
                    "title": f"{name} - 港澳CC配额报表",
                    "picUrl": f"data:image/jpeg;base64,{img_base64}",
                    "messageUrl": "https://cc.vipthink.cn"
                }
            }
            req = urllib.request.Request(
                DINGTALK_WEBHOOK,
                data=json.dumps(link_data).encode('utf-8'),
                headers={'Content-Type': 'application/json'}
            )
            try:
                with urllib.request.urlopen(req, timeout=30) as resp:
                    result = json.loads(resp.read().decode('utf-8'))
                    if result.get('errcode') == 0:
                        print(f"{name} sent successfully")
                    else:
                        print(f"{name} send failed: {result}")
            except Exception as e:
                print(f"{name} send error: {e}")

def main():
    print("="*50)
    print("Daily Task Started")
    print(f"Time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*50)
    
    if download_email():
        if generate_images():
            send_to_user()

if __name__ == "__main__":
    main()
