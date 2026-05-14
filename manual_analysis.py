from PIL import Image
import os

# 图片路径
image_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\course_packages.jpg"

# 打开图片
img = Image.open(image_path)
width, height = img.size

print(f"开始分析图片...")
print(f"图片尺寸: {width} x {height}")

# 将图片分成几个区域进行分析
# 假设图片包含多个课包信息，横向排列
num_sections = 4  # 假设有4个课包
section_width = width // num_sections

print(f"\n将图片分成 {num_sections} 个区域进行分析:")

for i in range(num_sections):
    left = i * section_width
    right = (i + 1) * section_width if i < num_sections - 1 else width
    
    # 裁剪区域
    section = img.crop((left, 0, right, height))
    section_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\section_{}.jpg".format(i+1)
    section.save(section_path)
    
    print(f"\n区域 {i+1}:")
    print(f"  位置: {left}-{right}px")
    print(f"  尺寸: {section.size}")
    print(f"  保存路径: {section_path}")

print(f"\n图片已分割成 {num_sections} 个区域")
print("请查看这些区域，并告诉我每个课包的具体信息")
