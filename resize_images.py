from PIL import Image
import os

base_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\产品知识"
output_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\resized"

os.makedirs(output_dir, exist_ok=True)

# Process each image - resize to fit within 2000x2000 while maintaining aspect ratio
for i in range(1, 5):
    filename = f"海外益智產品介紹0121(1)_0{i}.png"
    filepath = os.path.join(base_dir, filename)
    
    if not os.path.exists(filepath):
        continue
        
    print(f"\nProcessing {filename}...")
    
    with Image.open(filepath) as img:
        width, height = img.size
        print(f"  Original size: {width}x{height}")
        
        # Calculate new size - max 2000 pixels in either dimension
        max_size = 2000
        ratio = min(max_size / width, max_size / height)
        new_width = int(width * ratio)
        new_height = int(height * ratio)
        
        # Resize
        resized = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        # Save
        output_path = os.path.join(output_dir, f"resized_{i}.png")
        resized.save(output_path, optimize=True)
        print(f"  Resized to: {new_width}x{new_height}")
        print(f"  Saved to: {output_path}")

print(f"\nAll resized images saved to: {output_dir}")
