import base64
from PIL import Image
import io

# 图片路径
image_path = r"C:\Users\wangzengzeng\.openclaw\media\inbound\e8efbc6a-c605-40f0-9cf5-b7a958d80a72.png"

# 打开图片并转换为base64
with open(image_path, "rb") as image_file:
    encoded_string = base64.b64encode(image_file.read()).decode('utf-8')

# 保存base64编码
output_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\image_base64.txt"
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(encoded_string[:5000])  # 只保存前5000字符作为预览

print(f"Base64编码长度: {len(encoded_string)} 字符")
print(f"前500字符预览: {encoded_string[:500]}")
print(f"\n完整base64编码已准备好，可用于API调用")
