from pptx import Presentation
import os

ppt_path = r"C:\Users\wangzengzeng\.openclaw\media\outbound\0626a6d4-b32c-451a-8199-e823dfbce0d5.pptx"
output_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\ppt_content_clean.txt"

prs = Presentation(ppt_path)

with open(output_path, 'w', encoding='utf-8') as f:
    f.write(f"PPT 文件: {os.path.basename(ppt_path)}\n")
    f.write(f"总页数: {len(prs.slides)}\n")
    f.write("="*60 + "\n\n")
    
    for idx, slide in enumerate(prs.slides, 1):
        f.write(f"<!-- 第 {idx} 页 -->\n")
        
        # Extract text from all shapes
        for shape in slide.shapes:
            if hasattr(shape, "text") and shape.text.strip():
                f.write(shape.text + "\n")
        
        f.write("\n" + "="*60 + "\n\n")

print(f"内容已保存到: {output_path}")
print(f"共 {len(prs.slides)} 页")
