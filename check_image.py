from PIL import Image
import os

# 图片路径
image_path = r"C:\Users\wangzengzeng\.openclaw\media\inbound\e8efbc6a-c605-40f0-9cf5-b7a958d80a72.png"

# 打开图片并获取信息
img = Image.open(image_path)

print(f"图片格式: {img.format}")
print(f"图片模式: {img.mode}")
print(f"图片尺寸: {img.size}")
print(f"文件大小: {os.path.getsize(image_path) / 1024:.2f} KB")

# 保存一个副本到工作目录，方便查看
output_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\course_packages.png"
img.save(output_path)
print(f"\n图片已复制到: {output_path}")

# 尝试分割图片（如果是长图）
width, height = img.size
if height > 2000:
    print(f"\n图片较长 ({height}px)，分割成多段...")
    
    chunk_height = 1500
    num_chunks = (height + chunk_height - 1) // chunk_height
    
    for i in range(num_chunks):
        top = i * chunk_height
        bottom = min((i + 1) * chunk_height, height)
        
        chunk = img.crop((0, top, width, bottom))
        chunk_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\course_packages_part{}.png".format(i+1)
        chunk.save(chunk_path)
        print(f"  保存分段 {i+1}: {chunk_path}")
