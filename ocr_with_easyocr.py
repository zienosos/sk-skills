import easyocr
from PIL import Image
import os

# 图片路径
image_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\course_packages.jpg"
output_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\ocr_result.txt"

print("正在初始化OCR识别器...")
# 创建reader，支持中文和英文
reader = easyocr.Reader(['ch_sim', 'en'], gpu=False)

print(f"正在识别图片: {image_path}")
# 读取图片并识别文字
result = reader.readtext(image_path)

print(f"识别完成！共识别到 {len(result)} 个文本区域")

# 整理识别结果
with open(output_path, 'w', encoding='utf-8') as f:
    f.write("课包信息OCR识别结果\n")
    f.write("="*60 + "\n\n")
    
    for i, (bbox, text, conf) in enumerate(result, 1):
        f.write(f"[{i}] 置信度: {conf:.2f}\n")
        f.write(f"    内容: {text}\n\n")
    
    f.write("\n" + "="*60 + "\n")
    f.write("整理后的文本内容:\n")
    f.write("="*60 + "\n\n")
    
    # 按行整理
    all_text = '\n'.join([text for (_, text, _) in result])
    f.write(all_text)

print(f"\n识别结果已保存到: {output_path}")
print("\n识别内容预览:")
print("-" * 60)

# 显示前20行
for i, (bbox, text, conf) in enumerate(result[:20], 1):
    print(f"{i}. {text} (置信度: {conf:.2f})")

if len(result) > 20:
    print(f"\n... 还有 {len(result) - 20} 行内容")
