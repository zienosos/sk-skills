from PIL import Image
import pytesseract
import os

base_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\split_images"
output_file = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\product_knowledge\product_content.txt"

# Get all chunk files
chunks = sorted([f for f in os.listdir(base_dir) if f.endswith('.png')])

print(f"Found {len(chunks)} chunks to process")

with open(output_file, 'w', encoding='utf-8') as out:
    for chunk in chunks:
        chunk_path = os.path.join(base_dir, chunk)
        print(f"\nProcessing {chunk}...")
        
        try:
            with Image.open(chunk_path) as img:
                # Extract text using OCR
                text = pytesseract.image_to_string(img, lang='chi_sim+eng')
                out.write(f"\n{'='*60}\n")
                out.write(f"File: {chunk}\n")
                out.write(f"{'='*60}\n")
                out.write(text)
                out.write("\n")
                print(f"  Extracted {len(text)} characters")
        except Exception as e:
            print(f"  Error: {e}")

print(f"\nAll text saved to: {output_file}")
