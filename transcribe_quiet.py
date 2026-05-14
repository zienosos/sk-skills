import sys
import io
from faster_whisper import WhisperModel

# 设置UTF-8输出
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("Loading Whisper model...", flush=True)
model = WhisperModel("small", device="cpu", compute_type="int8")

audio_files = [
    r"C:\Users\wangzengzeng\.openclaw\media\outbound\92fd4b60-3a6d-4ec2-a6c6-8104ed63607b.mp3",
    r"C:\Users\wangzengzeng\.openclaw\media\outbound\c2d01647-b684-4eb0-abc3-3e53c7b6e8c8.mp3",
    r"C:\Users\wangzengzeng\.openclaw\media\outbound\1c406f27-8f02-4c42-8636-5742a838d806.mp3"
]

for i, audio_path in enumerate(audio_files, 1):
    print(f"Transcribing file {i}...", flush=True)
    
    try:
        segments, info = model.transcribe(audio_path, language="zh", beam_size=5)
        
        full_text = []
        for segment in segments:
            text = segment.text.strip()
            if text:
                full_text.append(text)
        
        # Save to file with UTF-8
        output_file = rf"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\transcript_{i}_clean.txt"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write("\n".join(full_text))
        print(f"Saved {i} to: {output_file}", flush=True)
        
    except Exception as e:
        print(f"Error file {i}: {e}", flush=True)

print("Done!", flush=True)
