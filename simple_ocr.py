from PIL import Image
import os

# 图片路径
image_path = r"C:\Users\wangzengzeng\.openclaw\media\inbound\e8efbc6a-c605-40f0-9cf5-b7a958d80a72.png"

# 打开图片
img = Image.open(image_path)

# 转换为RGB模式（如果需要）
if img.mode == 'RGBA':
    # 创建白色背景
    background = Image.new('RGB', img.size, (255, 255, 255))
    background.paste(img, mask=img.split()[3])  # 使用alpha通道作为mask
    img = background

# 保存为JPG格式（通常OCR对JPG支持更好）
jpg_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\course_packages.jpg"
img.save(jpg_path, 'JPEG', quality=95)
print(f"图片已转换为JPG: {jpg_path}")

# 获取图片信息
print(f"\n图片信息:")
print(f"  尺寸: {img.size}")
print(f"  模式: {img.mode}")
print(f"  格式: JPEG")

# 尝试用简单的像素分析来检测文字区域
width, height = img.size
print(f"\n图片宽度: {width}px, 高度: {height}px")
print(f"\n由于图片分析工具暂时不可用，建议:")
print(f"1. 直接查看图片: {jpg_path}")
print(f"2. 将图片中的文字手动输入发给我")
print(f"3. 等待easyocr安装完成后进行OCR识别")
