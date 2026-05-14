from PIL import Image
import os

base_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\split_images"
output_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\collage"

os.makedirs(output_dir, exist_ok=True)

# Process each page separately - create a grid layout
for page_num in range(1, 5):
    # Get chunks for this page
    chunks = sorted([f for f in os.listdir(base_dir) if f.startswith(f'page{page_num}_')])
    
    if not chunks:
        continue
    
    print(f"\nProcessing page {page_num} ({len(chunks)} chunks)...")
    
    # Load all chunks
    images = []
    for chunk in chunks:
        chunk_path = os.path.join(base_dir, chunk)
        img = Image.open(chunk_path)
        images.append(img)
    
    # For pages 1-3 (long images), create a 2-column layout
    if page_num <= 3:
        # Split into 2 columns
        mid = (len(images) + 1) // 2
        col1 = images[:mid]
        col2 = images[mid:]
        
        # Calculate dimensions
        col_width = max(img.width for img in images)
        col1_height = sum(img.height for img in col1)
        col2_height = sum(img.height for img in col2)
        max_height = max(col1_height, col2_height)
        
        # Create collage
        collage = Image.new('RGBA', (col_width * 2, max_height), (255, 255, 255, 255))
        
        # Paste column 1
        y = 0
        for img in col1:
            collage.paste(img, (0, y))
            y += img.height
        
        # Paste column 2
        y = 0
        for img in col2:
            collage.paste(img, (col_width, y))
            y += img.height
    else:
        # For page 4 (shorter), just stack horizontally
        total_width = sum(img.width for img in images)
        max_height = max(img.height for img in images)
        collage = Image.new('RGBA', (total_width, max_height), (255, 255, 255, 255))
        
        x = 0
        for img in images:
            collage.paste(img, (x, 0))
            x += img.width
    
    # Resize if too large (max 4000 pixels in any dimension)
    max_dim = 4000
    width, height = collage.size
    if width > max_dim or height > max_dim:
        ratio = min(max_dim / width, max_dim / height)
        new_size = (int(width * ratio), int(height * ratio))
        collage = collage.resize(new_size, Image.Resampling.LANCZOS)
        print(f"  Resized to {new_size}")
    
    # Save
    output_path = os.path.join(output_dir, f"page{page_num}_collage.png")
    collage.save(output_path, optimize=True)
    print(f"  Saved: {output_path} ({collage.size})")
    
    # Close images
    for img in images:
        img.close()

print(f"\nAll collages saved to: {output_dir}")
