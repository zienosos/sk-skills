import imaplib
import email
from email.header import decode_header
import base64
import os
import zipfile

EMAIL_HOST = "imap.exmail.qq.com"
EMAIL_USER = "wangzengzeng@hltn.com"
EMAIL_PASS = "Zien502366908"

def download_latest_email_zip():
    try:
        mail = imaplib.IMAP4_SSL(EMAIL_HOST)
        mail.login(EMAIL_USER, EMAIL_PASS)
        print("[OK] Email login successful!")
        
        mail.select("inbox")
        status, messages = mail.search(None, 'ALL')
        email_ids = messages[0].split()
        
        # 获取最新的匹配邮件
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
                break
        
        if not target_email_id:
            print("[WARN] No matching email found")
            mail.logout()
            return False, None
            
        print(f"Fetching email ID: {target_email_id}")
        
        status, msg_data = mail.fetch(target_email_id, '(RFC822)')
        raw_email = msg_data[0][1]
        msg = email.message_from_bytes(raw_email)
        
        subject, encoding = decode_header(msg["Subject"])[0]
        if isinstance(subject, bytes):
            subject = subject.decode('utf-8', errors='ignore')
        print(f"Subject: {subject}")
        print(f"Date: {msg['Date']}")
        
        # 下载ZIP附件
        download_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\attachments"
        os.makedirs(download_dir, exist_ok=True)
        
        zip_found = False
        for part in msg.walk():
            content_type = part.get_content_type()
            filename = part.get_filename()
            
            if filename:
                # 尝试解码
                try:
                    bytes_filename = part.get_payload(decode=True)
                    if bytes_filename:
                        # 尝试将payload解码为文件名
                        for charset in ['utf-8', 'gbk', 'gb2312', 'latin1']:
                            try:
                                decoded_filename = bytes_filename.decode(charset)
                                print(f"Found attachment (decoded): {decoded_filename}")
                                if decoded_filename.lower().endswith('.zip'):
                                    zip_path = os.path.join(download_dir, decoded_filename)
                                    with open(zip_path, 'wb') as f:
                                        f.write(part.get_payload(decode=True))
                                    print(f"[OK] Downloaded: {decoded_filename}")
                                    zip_found = True
                                    
                                    # 解压
                                    extract_dir = os.path.join(download_dir, "extracted")
                                    os.makedirs(extract_dir, exist_ok=True)
                                    
                                    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                                        zip_ref.extractall(extract_dir)
                                        extracted_files = zip_ref.namelist()
                                        print(f"[OK] Extracted {len(extracted_files)} files")
                                        for f in extracted_files:
                                            print(f"  - {f}")
                                    
                                    return True, extract_dir
                                break
                            except:
                                continue
                except:
                    pass
                
                print(f"Found attachment (raw): {filename}")
        
        if not zip_found:
            print("[WARN] No ZIP attachment found")
        
        mail.logout()
        return False, None
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return False, None

if __name__ == "__main__":
    success, extract_dir = download_latest_email_zip()
    if success:
        print(f"\n[OK] Done! Files extracted to: {extract_dir}")
