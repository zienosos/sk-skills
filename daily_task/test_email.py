import imaplib
import email
from email.header import decode_header
import os

# 邮箱配置
EMAIL_HOST = "imap.exmail.qq.com"
EMAIL_USER = "wangzengzeng@hltn.com"
EMAIL_PASS = "Zien502366908"

def connect_email():
    try:
        mail = imaplib.IMAP4_SSL(EMAIL_HOST)
        mail.login(EMAIL_USER, EMAIL_PASS)
        print("[OK] Email login successful!")
        
        mail.select("inbox")
        status, messages = mail.search(None, 'ALL')
        email_ids = messages[0].split()
        print(f"Inbox has {len(email_ids)} emails")
        
        # 获取最近的20封邮件检查
        recent = email_ids[-20:] if len(email_ids) >= 20 else email_ids
        print(f"Checking {len(recent)} recent emails for matching subject...")
        
        # 遍历最近的邮件查找匹配的
        target_keywords = ["益智运营", "分渠道配额策略", "配额策略"]
        
        for email_id in reversed(recent):
            status, msg_data = mail.fetch(email_id, '(RFC822)')
            raw_email = msg_data[0][1]
            msg = email.message_from_bytes(raw_email)
            
            subject, encoding = decode_header(msg["Subject"])[0]
            if isinstance(subject, bytes):
                try:
                    subject = subject.decode('utf-8')
                except:
                    subject = subject.decode('gbk', errors='ignore')
            
            # 检查是否包含目标关键词
            for kw in target_keywords:
                if kw in subject:
                    print(f"[FOUND] Email ID: {email_id}")
                    print(f"  Subject: {subject}")
                    print(f"  Date: {msg['Date']}")
                    
                    # 检查附件
                    for part in msg.walk():
                        content_disposition = part.get("Content-Disposition")
                        if content_disposition and "attachment" in content_disposition:
                            filename = part.get_filename()
                            print(f"  Attachment: {filename}")
                    break
        
        mail.logout()
        return True
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    connect_email()
