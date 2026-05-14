import json
import websocket
import urllib.request
import base64
import time
import imaplib
import email
import os
import zipfile
import io
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# Email settings
EMAIL_HOST = 'imap.exmail.qq.com'
EMAIL_USER = 'wangzengzeng@hltn.com'
EMAIL_PASS = 'XXXX'  # Need to find actual password

def download_latest_email_zip():
    try:
        mail = imaplib.IMAP4_SSL(EMAIL_HOST)
        mail.login(EMAIL_USER, EMAIL_PASS)
        mail.select('INBOX')
        
        status, messages = mail.search(None, 'ALL')
        mail_ids = messages[0].split()
        latest_id = mail_ids[-1]
        
        status, msg_data = mail.fetch(latest_id, '(RFC822)')
        raw_email = msg_data[0][1]
        msg = email.message_from_bytes(raw_email)
        
        subject = msg['Subject']
        print(f"Subject: {subject}")
        
        if '分渠道配额策略' in subject:
            for part in msg.walk():
                if part.get_content_disposition() == 'attachment':
                    filename = part.get_filename()
                    if filename and '.zip' in filename.lower():
                        print(f"Downloaded: {filename}")
                        zip_data = part.get_payload(decode=True)
                        with zipfile.ZipFile(io.BytesIO(zip_data)) as z:
                            z.extractall(r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output')
                            for f in z.namelist():
                                print(f"  - {f}")
                        return filename
        mail.logout()
    except Exception as e:
        print(f"Email error: {e}")
    return None

def read_excel():
    output_dir = r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output'
    for f in os.listdir(output_dir):
        if f.endswith('.xlsx') and not f.startswith('~'):
            return pd.read_excel(os.path.join(output_dir, f))
    return None

def filter_cc02_cc03(df):
    # Filter for 港澳CC02组 and 港澳CC03组
    mask = df['小组'].str.contains('港澳CC02组|港澳CC03组', na=False, regex=True)
    return df[mask]

def create_chart(data, title, filename, color='steelblue'):
    if data is None or len(data) == 0:
        print(f"No data for {title}")
        return
    
    # Sort by 转化率 descending
    data = data.sort_values('转化率', ascending=False)
    
    # Take top 20
    data = data.head(20)
    
    fig, ax = plt.subplots(figsize=(12, 8))
    bars = ax.barh(range(len(data)), data['转化率'].values, color=color)
    ax.set_yticks(range(len(data)))
    ax.set_yticklabels(data['组长'].values)
    ax.invert_yaxis()
    ax.set_xlabel('转化率')
    ax.set_title(title)
    
    # Add value labels
    for i, (bar, val) in enumerate(zip(bars, data['转化率'].values)):
        ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2, 
                f'{val:.2f}%', va='center', fontsize=8)
    
    plt.tight_layout()
    plt.savefig(filename, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {filename}")

def main():
    print("=== Daily Task: Quota Charts (Final) ===")
    
    # Download email
    print("[1/4] Downloading email...")
    download_latest_email_zip()
    
    # Read Excel
    print("[2/4] Reading Excel data...")
    df = read_excel()
    if df is None:
        print("No Excel file found!")
        return
    print(f"Total rows: {len(df)}")
    
    # Filter CC02 + CC03
    print("[3/4] Filtering for 港澳CC02组 + 港澳CC03组...")
    df_hk = filter_cc02_cc03(df)
    print(f"Hong Kong groups: {len(df_hk)} students")
    
    # Generate charts
    output_dir = r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output'
    
    # Check which report type we have
    if '海外投放' in str(df_hk.columns) or '海外投放' in str(df.columns):
        # Check for 海外投放 data
        overseas_cols = [c for c in df.columns if '海外' in str(c) or 'FB' in str(c) or '谷歌' in str(c)]
        if overseas_cols:
            create_chart(df_hk, '港澳CC组-海外投放转化率', 
                       os.path.join(output_dir, '海外投放_final.png'), 'steelblue')
    
    if 'KOL' in str(df.columns) or 'kol' in str(df.columns).lower():
        create_chart(df_hk, '港澳CC组-KOL转化率',
                   os.path.join(output_dir, 'KOL_final.png'), 'coral')
    
    print("[4/4] Done!")

if __name__ == '__main__':
    main()
