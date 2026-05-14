import sys
import io
from faster_whisper import WhisperModel

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("Loading Whisper model (tiny)...", flush=True)
model = WhisperModel("tiny", device="cpu", compute_type="int8")

audio_file = r"C:\Users\wangzengzeng\.openclaw\media\outbound\6dd97327-9b1e-4ce0-8cf3-480d166384a9.mp3"

print(f"Transcribing...", flush=True)

try:
    segments, info = model.transcribe(audio_file, language="zh", beam_size=5)
    
    full_text = []
    for segment in segments:
        text = segment.text.strip()
        if text:
            full_text.append(text)
    
    output_file = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\transcript_xiong.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(full_text))
    print(f"Saved to: {output_file}", flush=True)
    print(f"Text length: {len(full_text)} chars", flush=True)
        
except Exception as e:
    print(f"Error: {e}", flush=True)

print("Done!", flush=True)
