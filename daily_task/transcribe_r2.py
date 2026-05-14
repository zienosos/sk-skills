import faster_whisper, sys, os
sys.stdout.reconfigure(encoding='utf-8')
model = faster_whisper.WhisperModel('tiny')
f = r'C:\Users\wangzengzeng\.openclaw\media\outbound\df7e5239-765c-46bb-88ab-ebf30f2a2152.mp3'
out = r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\jiyou_rec2_raw.txt'
print('Starting...', flush=True)
result, info = model.transcribe(f, language='zh')
print(f'Duration: {info.duration}s', flush=True)
count = 0
with open(out, 'w', encoding='utf-8') as fp:
    for seg in result:
        fp.write(f'[{seg.start:.1f}s-{seg.end:.1f}s] {seg.text}\n')
        count += 1
        if count % 50 == 0:
            print(f'{count} segments...', flush=True)
print(f'Done, {count} segments', flush=True)
