import faster_whisper, sys, os
sys.stdout.reconfigure(encoding='utf-8')
model = faster_whisper.WhisperModel("base")
files = [
    (1, '課前', r'C:\Users\wangzengzeng\.openclaw\media\outbound\0238df9e-b3df-43fa-813b-e1d8e8394f1c.mp3'),
    (2, '課後', r'C:\Users\wangzengzeng\.openclaw\media\outbound\df7e5239-765c-46bb-88ab-ebf30f2a2152.mp3'),
]
for i, label, f in files:
    out_txt = rf'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\jiyou_rec{i}_raw.txt'
    out_analyze = rf'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\jiyou_rec{i}_analyze.txt'
    print(f'=== 錄音 {i} [{label}]: {os.path.basename(f)} ===', flush=True)
    result, info = model.transcribe(f, language="zh")
    print(f'Duration: {info.duration}s', flush=True)
    segs = []
    for seg in result:
        segs.append(f"[{seg.start:.1f}s-{seg.end:.1f}s] {seg.text}")
    text = '\n'.join(segs)
    with open(out_txt, 'w', encoding='utf-8') as out:
        out.write(text)
    print(f'Saved {len(segs)} segments to {os.path.basename(out_txt)}', flush=True)
    # Copy audio to case library
    dst_audio = rf'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\skills\sales-case-library\cases\jiyou\jiyou-002_pre_{label}.mp3'
    import shutil; shutil.copy2(f, dst_audio)
    print(f'Audio copied to case library', flush=True)
