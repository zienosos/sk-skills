import PyPDF2
import sys

sys.stdout.reconfigure(encoding='utf-8')

# 读取PDF文件
pdf_path = r'C:\Users\wangzengzeng\.openclaw\media\outbound\e18eb3f6-fb4a-4149-a442-63277343a7fa.pdf'

with open(pdf_path, 'rb') as file:
    pdf_reader = PyPDF2.PdfReader(file)
    num_pages = len(pdf_reader.pages)
    
    print(f"总页数: {num_pages}")
    print("=" * 80)
    
    for page_num in range(num_pages):
        page = pdf_reader.pages[page_num]
        text = page.extract_text()
        print(f"\n--- 第 {page_num + 1} 页 ---")
        print(text)
