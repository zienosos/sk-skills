import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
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
    """Decode RFC 2047 encoded filename"""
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
    """Download latest email with ZIP attachment"""
    print("[1/5] Connecting to email...")
    mail = imaplib.IMAP4_SSL(EMAIL_HOST)
    mail.login(EMAIL_USER, EMAIL_PASS)
    mail.select("inbox")
    
    # Search for emails with matching subject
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
    
    # Download ZIP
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
            
            # Extract
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(EXTRACTED_DIR)
                print(f"Extracted to: {EXTRACTED_DIR}")
            
            mail.logout()
            return True
    
    mail.logout()
    return False

def find_excel_file():
    """Find the extracted Excel file"""
    for f in os.listdir(EXTRACTED_DIR):
        if f.endswith('.xlsx'):
            return os.path.join(EXTRACTED_DIR, f)
    return None

def generate_charts():
    """Generate the two charts"""
    print("[2/5] Reading Excel data...")
    excel_path = find_excel_file()
    if not excel_path:
        print("Excel file not found!")
        return False
    
    df = pd.read_excel(excel_path)
    print(f"Total rows: {len(df)}")
    
    # Filter for HK groups
    print("[3/5] Filtering for 港澳CC02组 + 港澳CC03组...")
    hk_df = df[df['cc所属TL组别'].isin(['港澳CC02组', '港澳CC03组'])].copy()
    print(f"Hong Kong groups: {len(hk_df)} students")
    
    # Filter for 海外投放配额规则
    print("[4/5] Generating charts...")
    
    # Chart 1: 海外投放配额规则
    overseas_df = hk_df[hk_df['配额规则'].str.contains('海外投放', na=False)].copy()
    # Group by 配额规则 and calculate average 转化率
    overseas_chart = overseas_df.groupby('配额规则').agg({
        '转化率': 'mean',
        '单例子产能': 'mean',
        'ASP': 'mean'
    }).reset_index()
    overseas_chart = overseas_chart.sort_values('转化率', ascending=False)
    
    # Chart 2: KOL配额规则
    kol_df = hk_df[hk_df['配额规则'].str.contains('KOL', na=False)].copy()
    kol_chart = kol_df.groupby('配额规则').agg({
        '转化率': 'mean',
        '单例子产能': 'mean',
        'ASP': 'mean'
    }).reset_index()
    kol_chart = kol_chart.sort_values('转化率', ascending=False)
    
    # Create charts
    fig, axes = plt.subplots(2, 1, figsize=(14, 12))
    
    # Chart 1: 海外投放配额规则
    ax1 = axes[0]
    bars1 = ax1.barh(range(len(overseas_chart)), overseas_chart['转化率'].values, color='steelblue')
    ax1.set_yticks(range(len(overseas_chart)))
    ax1.set_yticklabels(overseas_chart['配额规则'].values, fontsize=9)
    ax1.set_xlabel('转化率 (%)')
    ax1.set_title('海外投放配额规则 (按转化率排序)', fontsize=14, fontweight='bold')
    ax1.invert_yaxis()
    
    # Add value labels
    for i, (bar, val) in enumerate(zip(bars1, overseas_chart['转化率'].values)):
        ax1.text(val + 0.5, i, f'{val:.2f}%', va='center', fontsize=8)
    
    # Chart 2: KOL配额规则
    ax2 = axes[1]
    if len(kol_chart) > 0:
        bars2 = ax2.barh(range(len(kol_chart)), kol_chart['转化率'].values, color='coral')
        ax2.set_yticks(range(len(kol_chart)))
        ax2.set_yticklabels(kol_chart['配额规则'].values, fontsize=9)
        ax2.set_xlabel('转化率 (%)')
        ax2.set_title('KOL配额规则 (按转化率排序)', fontsize=14, fontweight='bold')
        ax2.invert_yaxis()
        
        for i, (bar, val) in enumerate(zip(bars2, kol_chart['转化率'].values)):
            ax2.text(val + 0.5, i, f'{val:.2f}%', va='center', fontsize=8)
    else:
        ax2.text(0.5, 0.5, 'No KOL data found', ha='center', va='center', transform=ax2.transAxes)
        ax2.set_title('KOL配额规则 (无数据)', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    
    # Save
    output_path = os.path.join(OUTPUT_DIR, f'quota_charts_{datetime.date.today().strftime("%Y%m%d")}.png')
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"[5/5] Charts saved: {output_path}")
    
    # Also save to desktop for easy viewing
    desktop_path = r"C:\Users\wangzengzeng\Desktop\quota_charts.png"
    plt.savefig(desktop_path, dpi=150, bbox_inches='tight')
    print(f"Also saved to desktop: {desktop_path}")
    
    return output_path

if __name__ == "__main__":
    print("=== Daily Task: Generate Quota Charts ===")
    print()
    
    # Step 1: Download email
    if download_latest_email_zip():
        # Step 2: Generate charts
        output_path = generate_charts()
        if output_path:
            print("\n=== DONE ===")
            print(f"Output: {output_path}")
