import imaplib
import email
from email.header import decode_header
import base64
import os

EMAIL_HOST = "imap.exmail.qq.com"
EMAIL_USER = "wangzengzeng@hltn.com"
EMAIL_PASS = "Zien502366908"

def decode_filename(encoded_filename):
    """解码邮件附件文件名"""
    if encoded_filename.startswith('=?'):
        try:
            parts = encoded_filename.split('?')
            if len(parts) >= 4:
                encoding = parts[1]
                encoded = parts[3]
                if encoding.upper() == 'B':
                    return base64.b64decode(encoded).decode('utf-8')
        except:
            pass
    return encoded_filename

def check_email_attachments():
    try:
        mail = imaplib.IMAP4_SSL(EMAIL_HOST)
        mail.login(EMAIL_USER, EMAIL_PASS)
        print("[OK] Email login successful!")
        
        mail.select("inbox")
        status, messages = mail.search(None, 'ALL')
        email_ids = messages[0].split()
        
        # 获取ID为121的邮件
        target_email_id = b'121'
        print(f"Fetching email ID: {target_email_id}")
        
        status, msg_data = mail.fetch(target_email_id, '(RFC822)')
        raw_email = msg_data[0][1]
        msg = email.message_from_bytes(raw_email)
        
        subject, encoding = decode_header(msg["Subject"])[0]
        if isinstance(subject, bytes):
            subject = subject.decode('utf-8', errors='ignore')
        print(f"Subject: {subject}")
        print(f"Date: {msg['Date']}")
        
        print("\n--- All parts ---")
        part_num = 0
        for part in msg.walk():
            part_num += 1
            content_type = part.get_content_type()
            content_disposition = part.get("Content-Disposition")
            filename = part.get_filename()
            
            if filename:
                filename = decode_filename(filename)
            
            print(f"Part {part_num}:")
            print(f"  Content-Type: {content_type}")
            print(f"  Content-Disposition: {content_disposition}")
            print(f"  Filename: {filename}")
            
            # 如果是zip或excel，下载它
            if filename and any(ext in filename.lower() for ext in ['.zip', '.xlsx', '.xls', '.csv']):
                download_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\attachments"
                os.makedirs(download_dir, exist_ok=True)
                
                file_path = os.path.join(download_dir, filename)
                try:
                    payload = part.get_payload(decode=True)
                    if payload:
                        with open(file_path, 'wb') as f:
                            f.write(payload)
                        print(f"  [OK] Downloaded to: {file_path}")
                except Exception as e:
                    print(f"  [ERROR] Download failed: {e}")
        
        mail.logout()
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    check_email_attachments()
