import sys
import io
from faster_whisper import WhisperModel

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("Loading Whisper model...", flush=True)
model = WhisperModel("small", device="cpu", compute_type="int8")

audio_files = [
    r"C:\Users\wangzengzeng\.openclaw\media\outbound\1f8e9e4e-3110-4bf3-94cb-d12a67ea1e96.mp3",
    r"C:\Users\wangzengzeng\.openclaw\media\outbound\70044d5b-7fb8-46c9-9d44-e16b3991d046.mp3",
    r"C:\Users\wangzengzeng\.openclaw\media\outbound\c43ded79-6714-4b8c-ba39-b5e6865659f5.mp3"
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
        
        output_file = rf"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\transcript_new_{i}.txt"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write("\n".join(full_text))
        print(f"Saved {i} to: {output_file}", flush=True)
        
    except Exception as e:
        print(f"Error file {i}: {e}", flush=True)

print("Done!", flush=True)
