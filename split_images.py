from PIL import Image
import os

base_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\产品知识"
output_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\split_images"

os.makedirs(output_dir, exist_ok=True)

# Process each image
for i in range(1, 5):
    filename = f"海外益智產品介紹0121(1)_0{i}.png"
    filepath = os.path.join(base_dir, filename)
    
    if not os.path.exists(filepath):
        continue
        
    print(f"\nProcessing {filename}...")
    
    with Image.open(filepath) as img:
        width, height = img.size
        print(f"  Original size: {width}x{height}")
        
        # Split into chunks of max 4000 pixels height
        chunk_height = 4000
        num_chunks = (height + chunk_height - 1) // chunk_height
        
        for j in range(num_chunks):
            top = j * chunk_height
            bottom = min((j + 1) * chunk_height, height)
            
            chunk = img.crop((0, top, width, bottom))
            chunk_filename = f"page{i}_chunk{j+1}.png"
            chunk_path = os.path.join(output_dir, chunk_filename)
            chunk.save(chunk_path)
            print(f"  Saved {chunk_filename} ({width}x{bottom-top})")

print(f"\nAll chunks saved to: {output_dir}")
