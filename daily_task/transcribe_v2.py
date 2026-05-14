import faster_whisper, sys, os, datetime
sys.stdout.reconfigure(encoding='utf-8')
model = faster_whisper.WhisperModel("base")
files = [
    (1, r'C:\Users\wangzengzeng\.openclaw\media\outbound\c8e63e8f-9b70-4d5c-b6f0-1003b42d0b23.mp3'),
    (2, r'C:\Users\wangzengzeng\.openclaw\media\outbound\73a8e51a-f3cc-44db-ae46-605abe8e00ab.mp3'),
]
out_file = r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\transcripts.txt'
with open(out_file, 'w', encoding='utf-8') as out:
    for i, f in files:
        print(f'=== 錄音 {i}: {os.path.basename(f)} ===', flush=True)
        out.write(f'=== 錄音 {i}: {os.path.basename(f)} ===\n')
        result, info = model.transcribe(f, language="zh")
        out.write(f'Duration: {info.duration}s\n')
        print(f'Duration: {info.duration}s', flush=True)
        seg_count = 0
        for seg in result:
            line = f"[{seg.start:.1f}s-{seg.end:.1f}s] {seg.text}"
            out.write(line + '\n')
            print(line, flush=True)
            seg_count += 1
        out.write('\n')
        print(f'  Total segments: {seg_count}', flush=True)
print('Done!', flush=True)
