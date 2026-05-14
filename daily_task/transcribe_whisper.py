import whisper
import sys
import os

model = whisper.load_model("base")
print("Model loaded successfully")

audio_file = sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\wangzengzeng\.openclaw\media\outbound\b82a7acf-c6db-42f8-8e6b-9de4c8c0e679.mp3"
output_file = sys.argv[2] if len(sys.argv) > 2 else r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\audio1.txt"

result = model.transcribe(audio_file, language='zh', verbose=True)

with open(output_file, "w", encoding="utf-8") as f:
    for segment in result["segments"]:
        start = segment["start"]
        end = segment["end"]
        text = segment["text"]
        f.write(f"[{start:.2f} - {end:.2f}] {text}\n")

print(f"Transcription saved to {output_file}")
print(f"Total segments: {len(result['segments'])}")
