import sys
import io
from faster_whisper import WhisperModel

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("Loading Whisper model...", flush=True)
model = WhisperModel("tiny", device="cpu", compute_type="int8")

audio_files = [
    r"C:\Users\wangzengzeng\.openclaw\media\outbound\4c405453-1c54-407e-83c4-14983ca76efa.mp3",
    r"C:\Users\wangzengzeng\.openclaw\media\outbound\3ee0e280-1aa8-4ccd-8fdf-2e11aaf61159.mp3",
    r"C:\Users\wangzengzeng\.openclaw\media\outbound\e06bfd64-3ab7-468c-b994-a62643164dad.mp3"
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
        
        output_file = rf"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\transcript_wangying_{i}.txt"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write("\n".join(full_text))
        print(f"Saved {i} to: {output_file}", flush=True)
        
    except Exception as e:
        print(f"Error file {i}: {e}", flush=True)

print("All done!", flush=True)
