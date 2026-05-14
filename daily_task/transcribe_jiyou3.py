import faster_whisper, sys, os
sys.stdout.reconfigure(encoding='utf-8')
print('Loading model...', flush=True)
model = faster_whisper.WhisperModel('tiny')
files = [
    ('recA', '課前①', r'C:\Users\wangzengzeng\.openclaw\media\outbound\dea5fc31-f037-43cb-ac7e-cf7d8dd53c32.mp3'),
    ('recB', '課前②', r'C:\Users\wangzengzeng\.openclaw\media\outbound\965f22ce-9ac6-4607-bbc3-c57f66bdede9.mp3'),
    ('recC', '課後①', r'C:\Users\wangzengzeng\.openclaw\media\outbound\1976c49d-35ba-4bd1-bada-1cf35ef886b8.mp3'),
]
dst_dir = r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\skills\sales-case-library\cases\jiyou'
for fid, label, f in files:
    out_txt = rf'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\{fid}_raw.txt'
    print(f'=== {label} ===', flush=True)
    result, info = model.transcribe(f, language='zh')
    print(f'Duration: {info.duration}s', flush=True)
    count = 0
    with open(out_txt, 'w', encoding='utf-8') as fp:
        for seg in result:
            fp.write(f'[{seg.start:.1f}s-{seg.end:.1f}s] {seg.text}\n')
            count += 1
    print(f'{label}: {count} segments saved', flush=True)
    # copy audio
    import shutil
    shutil.copy2(f, rf'{dst_dir}\{fid}_audio.mp3')
print('ALL DONE', flush=True)
