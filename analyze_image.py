from PIL import Image
import pytesseract
import os

# 图片路径
image_path = r"C:\Users\wangzengzeng\.openclaw\media\inbound\e8efbc6a-c605-40f0-9cf5-b7a958d80a72.png"
output_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\image_text.txt"

# 打开图片
img = Image.open(image_path)

# 使用OCR提取文字
try:
    text = pytesseract.image_to_string(img, lang='chi_sim+eng')
    
    # 保存到文件
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("图片OCR识别结果：\n")
        f.write("="*60 + "\n\n")
        f.write(text)
    
    print("OCR识别成功！")
    print(f"结果已保存到: {output_path}")
    print("\n识别内容预览（前1000字符）：")
    print(text[:1000])
except Exception as e:
    print(f"OCR识别失败: {e}")
    print("尝试不使用语言包...")
    try:
        text = pytesseract.image_to_string(img)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("图片OCR识别结果（无语言包）：\n")
            f.write("="*60 + "\n\n")
            f.write(text)
        print("基础OCR识别成功！")
        print(f"结果已保存到: {output_path}")
        print("\n识别内容预览（前1000字符）：")
        print(text[:1000])
    except Exception as e2:
        print(f"基础OCR也失败: {e2}")
