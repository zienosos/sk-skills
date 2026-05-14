import whisper
import av
import numpy as np

audio_path = r'C:\Users\wangzengzeng\.openclaw\media\outbound\f03e2245-9d68-4d32-8d56-404125a6679c.mp3'

# Load audio using av
container = av.open(audio_path)
stream = container.streams.audio[0]

# Resample to 16kHz mono
resampler = av.audio.resampler.AudioResampler(format='s16', layout='mono', rate=16000)

all_samples = []
frame_count = 0
for frame in container.decode(stream):
    if frame is not None:
        frames_to_process = frame if isinstance(frame, list) else [frame]
        for f in frames_to_process:
            resampled = resampler.resample(f)
            if resampled is not None:
                for r in (resampled if isinstance(resampled, list) else [resampled]):
                    samples = r.to_ndarray()
                    all_samples.append(samples.squeeze())
                    frame_count += 1
                    if frame_count > 600:
                        break
        if frame_count > 600:
            break

container.close()

audio_data = np.concatenate(all_samples) if len(all_samples) > 0 else np.array([])
audio_float = audio_data.astype(np.float32) / 32768.0

model = whisper.load_model('tiny')
result = model.transcribe(audio_float, fp16=False)

with open('transcript_output.txt', 'w', encoding='utf-8') as f:
    f.write(result['text'])

print("Transcript saved to transcript_output.txt")
