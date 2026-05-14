import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
import os
import sys
import imaplib
import email
from email.header import decode_header
import base64
import zipfile
import datetime

# Set font for Chinese
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# Paths
WORK_DIR = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task"
ATTACHMENTS_DIR = os.path.join(WORK_DIR, "attachments")
EXTRACTED_DIR = os.path.join(ATTACHMENTS_DIR, "extracted")
OUTPUT_DIR = os.path.join(WORK_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Email config
EMAIL_HOST = "imap.exmail.qq.com"
EMAIL_USER = "wangzengzeng@hltn.com"
EMAIL_PASS = "Zien502366908"

def decode_rfc2047_filename(encoded_filename):
    if encoded_filename.startswith('=?'):
        try:
            decoded_parts = decode_header(encoded_filename)
            for part, encoding in decoded_parts:
                if isinstance(part, bytes):
                    if encoding:
                        return part.decode(encoding)
                    else:
                        return part.decode('utf-8', errors='ignore')
        except:
            pass
    return encoded_filename

def download_latest_email_zip():
    print("[1/6] Connecting to email...")
    mail = imaplib.IMAP4_SSL(EMAIL_HOST)
    mail.login(EMAIL_USER, EMAIL_PASS)
    mail.select("inbox")
    
    status, messages = mail.search(None, 'ALL')
    email_ids = messages[0].split()
    
    target_email_id = None
    for email_id in reversed(email_ids):
        status, msg_data = mail.fetch(email_id, '(RFC822)')
        raw_email = msg_data[0][1]
        msg = email.message_from_bytes(raw_email)
        subject, encoding = decode_header(msg["Subject"])[0]
        if isinstance(subject, bytes):
            subject = subject.decode('utf-8', errors='ignore')
        if '分渠道配额策略' in subject:
            target_email_id = email_id
            print(f"Found email: {subject}")
            break
    
    if not target_email_id:
        print("No matching email found!")
        return False
    
    status, msg_data = mail.fetch(target_email_id, '(RFC822)')
    raw_email = msg_data[0][1]
    msg = email.message_from_bytes(raw_email)
    
    for part in msg.walk():
        if part.get_content_type() == 'application/zip':
            filename = decode_rfc2047_filename(part.get_filename())
            zip_path = os.path.join(ATTACHMENTS_DIR, filename)
            with open(zip_path, 'wb') as f:
                f.write(part.get_payload(decode=True))
            print(f"Downloaded: {filename}")
            
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(EXTRACTED_DIR)
                print(f"Extracted!")
            
            mail.logout()
            return True
    
    mail.logout()
    return False

def find_excel_file():
    for f in os.listdir(EXTRACTED_DIR):
        if f.endswith('.xlsx'):
            return os.path.join(EXTRACTED_DIR, f)
    return None

def generate_charts():
    print("[2/6] Reading Excel data...")
    excel_path = find_excel_file()
    if not excel_path:
        print("Excel file not found!")
        return False
    
    df = pd.read_excel(excel_path)
    print(f"Total rows: {len(df)}")
    
    # Filter: 港澳CC02组 + 港澳CC03组
    print("[3/6] Filtering for 港澳CC02组 + 港澳CC03组...")
    hk_df = df[
        (df['cc所属TL组别'] == '港澳CC02组') | 
        (df['cc所属TL组别'] == '港澳CC03组')
    ].copy()
    print(f"Hong Kong groups: {len(hk_df)} students")
    
    # Chart 1: 海外投放
    print("[4/6] Generating Chart 1 - 海外投放...")
    overseas_df = hk_df[
        hk_df['配额规则'].str.contains('【港澳-港澳CC组】海外投放主投_FB谷歌_例子转化率', na=False)
    ].copy()
    
    if len(overseas_df) > 0:
        overseas_chart = overseas_df[['cc姓名', '转化率', '配额', '单例子产能']].copy()
        overseas_chart = overseas_chart.sort_values('转化率', ascending=False)
        
        fig1, ax1 = plt.subplots(figsize=(12, max(8, len(overseas_chart) * 0.4)))
        bars1 = ax1.barh(range(len(overseas_chart)), overseas_chart['转化率'].values, color='steelblue')
        ax1.set_yticks(range(len(overseas_chart)))
        ax1.set_yticklabels(overseas_chart['cc姓名'].values, fontsize=9)
        ax1.set_xlabel('转化率 (%)')
        ax1.set_title('海外投放转化率 (港澳CC02/CC03组)', fontsize=14, fontweight='bold')
        ax1.invert_yaxis()
        
        for i, val in enumerate(overseas_chart['转化率'].values):
            ax1.text(val + 0.5, i, f'{val:.2f}%', va='center', fontsize=8)
        
        plt.tight_layout()
        output1 = os.path.join(OUTPUT_DIR, f'overseas_conversion_{datetime.date.today().strftime("%Y%m%d")}.png')
        plt.savefig(output1, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"Saved: {output1}")
    else:
        print("No overseas data found!")
    
    # Chart 2: KOL
    print("[5/6] Generating Chart 2 - KOL...")
    kol_df = hk_df[
        hk_df['配额规则'].str.contains('【港澳_港澳CC01组】KOL_例子转化率', na=False)
    ].copy()
    
    if len(kol_df) > 0:
        kol_chart = kol_df[['cc姓名', '转化率', '配额', '单例子产能']].copy()
        kol_chart = kol_chart.sort_values('转化率', ascending=False)
        
        fig2, ax2 = plt.subplots(figsize=(12, max(6, len(kol_chart) * 0.4)))
        bars2 = ax2.barh(range(len(kol_chart)), kol_chart['转化率'].values, color='coral')
        ax2.set_yticks(range(len(kol_chart)))
        ax2.set_yticklabels(kol_chart['cc姓名'].values, fontsize=9)
        ax2.set_xlabel('转化率 (%)')
        ax2.set_title('KOL转化率 (港澳CC02/CC03组)', fontsize=14, fontweight='bold')
        ax2.invert_yaxis()
        
        for i, val in enumerate(kol_chart['转化率'].values):
            ax2.text(val + 0.5, i, f'{val:.2f}%', va='center', fontsize=8)
        
        plt.tight_layout()
        output2 = os.path.join(OUTPUT_DIR, f'kol_conversion_{datetime.date.today().strftime("%Y%m%d")}.png')
        plt.savefig(output2, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"Saved: {output2}")
    else:
        print("No KOL data found!")
    
    # Copy to desktop
    desktop = r"C:\Users\wangzengzeng\Desktop"
    if os.path.exists(output1):
        import shutil
        shutil.copy(output1, os.path.join(desktop, 'chart1_overseas.png'))
    if os.path.exists(output2):
        import shutil
        shutil.copy(output2, os.path.join(desktop, 'chart2_kol.png'))
    
    print("[6/6] Done!")
    return True

if __name__ == "__main__":
    print("=== Daily Task: Quota Charts ===\n")
    if download_latest_email_zip():
        generate_charts()
        print("\n=== COMPLETE ===")
