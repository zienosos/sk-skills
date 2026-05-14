import faster_whisper, sys, os
sys.stdout.reconfigure(encoding='utf-8')
model = faster_whisper.WhisperModel("base")
files = [
    r'C:\Users\wangzengzeng\.openclaw\media\outbound\c8e63e8f-9b70-4d5c-b6f0-1003b42d0b23.mp3',
    r'C:\Users\wangzengzeng\.openclaw\media\outbound\73a8e51a-f3cc-44db-ae46-605abe8e00ab.mp3',
]
for i, f in enumerate(files):
    print(f'=== 錄音 {i+1}: {os.path.basename(f)} ===')
    result, info = model.transcribe(f, language="zh")
    print(f'Duration: {info.duration}s')
    for seg in result:
        print(f"[{seg.start:.1f}s-{seg.end:.1f}s] {seg.text}")
    print()
