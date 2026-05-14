from PIL import Image, ImageEnhance
import easyocr
import os

# 图片路径
image_path = r"C:\Users\wangzengzeng\.openclaw\media\inbound\e8efbc6a-c605-40f0-9cf5-b7a958d80a72.png"

# 打开图片
img = Image.open(image_path)

# 图像增强
# 1. 提高对比度
enhancer = ImageEnhance.Contrast(img)
img_enhanced = enhancer.enhance(2.0)

# 2. 提高锐度
enhancer = ImageEnhance.Sharpness(img_enhanced)
img_enhanced = enhancer.enhance(2.0)

# 保存增强后的图片
enhanced_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\course_packages_enhanced.png"
img_enhanced.save(enhanced_path)

print("图片已增强并保存")
print(f"原图尺寸: {img.size}")

# 转换为RGB（如果需要）
if img_enhanced.mode == 'RGBA':
    background = Image.new('RGB', img_enhanced.size, (255, 255, 255))
    background.paste(img_enhanced, mask=img_enhanced.split()[3])
    img_enhanced = background

# 保存为JPG
jpg_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\course_packages_enhanced.jpg"
img_enhanced.save(jpg_path, 'JPEG', quality=95)

print(f"增强后图片已保存: {jpg_path}")

# 使用OCR重新识别
print("\n正在进行OCR识别...")
reader = easyocr.Reader(['ch_sim', 'en'], gpu=False)
result = reader.readtext(jpg_path)

print(f"识别完成！共识别到 {len(result)} 个文本区域")

# 保存详细结果
output_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\ocr_enhanced_result.txt"
with open(output_path, 'w', encoding='utf-8') as f:
    f.write("增强后图片OCR识别结果\n")
    f.write("="*60 + "\n\n")
    
    for i, (bbox, text, conf) in enumerate(result, 1):
        f.write(f"[{i}] 置信度: {conf:.2f} | 内容: {text}\n")
    
    f.write("\n" + "="*60 + "\n")
    f.write("所有识别文本:\n")
    f.write("="*60 + "\n\n")
    
    for (_, text, _) in result:
        f.write(text + "\n")

print(f"\n详细结果已保存到: {output_path}")
print("\n识别内容:")
print("-" * 60)
for i, (bbox, text, conf) in enumerate(result[:30], 1):
    print(f"{i}. {text} (置信度: {conf:.2f})")
