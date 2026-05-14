import faster_whisper, sys, os
sys.stdout.reconfigure(encoding='utf-8')

# Use batched model for speed
model = faster_whisper.BatchedInferencePipeline(model="base")

files = [
    (1, r'C:\Users\wangzengzeng\.openclaw\media\outbound\c8e63e8f-9b70-4d5c-b6f0-1003b42d0b23.mp3'),
    (2, r'C:\Users\wangzengzeng\.openclaw\media\outbound\73a8e51a-f3cc-44db-ae46-605abe8e00ab.mp3'),
]

for i, f in files:
    print(f'=== 錄音 {i}: {os.path.basename(f)} ===', flush=True)
    result, info = model.transcribe(f, language="zh", batch_size=16)
    print(f'Duration: {info.duration}s', flush=True)
    segs = []
    for seg in result:
        segs.append(f"[{seg.start:.1f}s-{seg.end:.1f}s] {seg.text}")
    
    out_path = rf'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\rec{i}_transcript.txt'
    with open(out_path, 'w', encoding='utf-8') as out:
        out.write(f'=== 錄音 {i} ===\n')
        out.write(f'Duration: {info.duration}s\n')
        out.write('\n'.join(segs))
    print(f'Written {len(segs)} segments to rec{i}_transcript.txt', flush=True)
    for s in segs:
        print(s)
    print()
