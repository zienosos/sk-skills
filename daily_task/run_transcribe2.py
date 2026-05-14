import os
import whisper

# Add ffmpeg to PATH
ffmpeg_dir = r"C:\Users\wangzengzeng"
os.environ["PATH"] = ffmpeg_dir + os.pathsep + os.environ.get("PATH", "")

audio_file = r"C:\Users\wangzengzeng\.openclaw\media\outbound\1e4c81c6-4cce-4e64-b601-2ae4fb7bfb77.mp3"
output_file = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\audio2.txt"

print(f"Loading model...")
model = whisper.load_model("base")
print(f"Model loaded")

print(f"Transcribing {audio_file}...")
result = model.transcribe(audio_file, language='zh', verbose=False)
print(f"Transcription complete, {len(result['segments'])} segments")

with open(output_file, "w", encoding="utf-8") as f:
    for segment in result["segments"]:
        start = segment["start"]
        end = segment["end"]
        text = segment["text"]
        f.write(f"[{start:.2f} - {end:.2f}] {text}\n")

print(f"Saved to {output_file}")
