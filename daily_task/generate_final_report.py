import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils.dataframe import dataframe_to_rows
import os
import sys
import imaplib
import email
from email.header import decode_header
import zipfile
import datetime
import shutil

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

def download_email():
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
            print(f"Found: {subject}")
            break
    
    if not target_email_id:
        print("No email found!")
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
            
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(EXTRACTED_DIR)
            
            mail.logout()
            return True
    
    mail.logout()
    return False

def find_excel():
    for f in os.listdir(EXTRACTED_DIR):
        if f.endswith('.xlsx'):
            return os.path.join(EXTRACTED_DIR, f)
    return None

def generate_excel_report():
    print("[2/6] Reading Excel...")
    excel_path = find_excel()
    if not excel_path:
        print("Excel not found!")
        return False
    
    df = pd.read_excel(excel_path)
    
    # Filter: 港澳CC02组 + 港澳CC03组
    print("[3/6] Filtering...")
    hk_df = df[
        (df['cc所属TL组别'] == '港澳CC02组') | 
        (df['cc所属TL组别'] == '港澳CC03组')
    ].copy()
    print(f"HK CC02/CC03: {len(hk_df)} students")
    
    # Create two sheets
    sheets = {
        '海外投放': hk_df[hk_df['配额规则'].str.contains('【港澳-港澳CC组】海外投放主投_FB谷歌_例子转化率', na=False)],
        'KOL': hk_df[hk_df['配额规则'].str.contains('【港澳_港澳CC01组】KOL_例子转化率', na=False)]
    }
    
    # Sort by 等级 (S>A>D), then by GMV desc
    grade_order = {'S': 0, 'A': 1, 'D': 2}
    for sheet_name, sheet_df in sheets.items():
        sheet_df['等级_order'] = sheet_df['等级'].map(grade_order).fillna(3)
        sheet_df = sheet_df.sort_values(['等级_order', 'GMV'], ascending=[True, False])
        sheets[sheet_name] = sheet_df.drop('等级_order', axis=1)
    
    print(f"Overseas: {len(sheets['海外投放'])} rows")
    print(f"KOL: {len(sheets['KOL'])} rows")
    
    # Create Excel with formatting
    print("[4/6] Creating Excel report...")
    wb = Workbook()
    wb.remove(wb.active)  # Remove default sheet
    
    # Colors
    header_fill = PatternFill(start_color="4A4A4A", end_color="4A4A4A", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True, size=11)
    s_fill = PatternFill(start_color="FFB347", end_color="FFB347", fill_type="solid")  # Orange for S
    a_fill = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")  # Yellow for A
    d_fill = PatternFill(start_color="FF6B6B", end_color="FF6B6B", fill_type="solid")  # Red for D
    
    thin_border = Border(
        left=Side(style='thin', color='CCCCCC'),
        right=Side(style='thin', color='CCCCCC'),
        top=Side(style='thin', color='CCCCCC'),
        bottom=Side(style='thin', color='CCCCCC')
    )
    
    columns = ['老师id', 'cc姓名', 'cc所属SD组别', 'cc所属SM组别', 'cc所属TL组别', 
               '配额规则', '等级', '配额', '单例子产能', 'ASP', 'GMV', 
               '转化率', '分子', '分母', '刷新时间']
    
    for sheet_name, sheet_df in sheets.items():
        ws = wb.create_sheet(title=sheet_name)
        
        # Header row
        for col_idx, col_name in enumerate(columns, 1):
            cell = ws.cell(row=1, column=col_idx, value=col_name)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = thin_border
            ws.column_dimensions[cell.column_letter].width = 15
        
        # Data rows
        for row_idx, row in enumerate(sheet_df[columns].values, 2):
            # Determine grade and fill color
            grade_idx = columns.index('等级')
            grade = str(row[grade_idx]) if row[grade_idx] else 'D'
            
            if grade == 'S':
                row_fill = s_fill
            elif grade == 'A':
                row_fill = a_fill
            else:
                row_fill = d_fill
            
            for col_idx, value in enumerate(row, 1):
                cell = ws.cell(row=row_idx, column=col_idx)
                
                # Format values
                if col_name == '转化率' and isinstance(value, (int, float)):
                    cell.value = value / 100 if value > 1 else value  # Convert to decimal if > 1
                    cell.number_format = '0.00%'
                elif col_name in ['配额', '分子', '分母', 'GMV'] and isinstance(value, (int, float)):
                    cell.value = int(value) if pd.notna(value) else 0
                else:
                    cell.value = value
                
                cell.fill = row_fill
                cell.border = thin_border
                cell.alignment = Alignment(horizontal='center', vertical='center')
        
        # Set column widths
        ws.column_dimensions['A'].width = 12  # 老师id
        ws.column_dimensions['B'].width = 12  # cc姓名
        ws.column_dimensions['F'].width = 40  # 配额规则
        ws.column_dimensions['O'].width = 20  # 刷新时间
    
    # Save
    output_file = os.path.join(OUTPUT_DIR, f'港澳CC配额报表_{datetime.date.today().strftime("%Y%m%d")}.xlsx')
    wb.save(output_file)
    print(f"[5/6] Saved: {output_file}")
    
    # Copy to desktop
    desktop_file = r"C:\Users\wangzengzeng\Desktop\港澳CC配额报表.xlsx"
    shutil.copy(output_file, desktop_file)
    print(f"[6/6] Copied to desktop")
    
    return output_file

if __name__ == "__main__":
    print("=== Daily Task: Quota Report ===\n")
    if download_email():
        generate_excel_report()
        print("\n=== DONE ===")
