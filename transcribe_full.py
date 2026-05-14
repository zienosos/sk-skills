import whisper
import av
import numpy as np

audio_path = r'C:\Users\wangzengzeng\.openclaw\media\outbound\f03e2245-9d68-4d32-8d56-404125a6679c.mp3'

print("Loading audio...")
container = av.open(audio_path)
stream = container.streams.audio[0]
print(f"Audio: {stream.codec_context.sample_rate}Hz, {stream.codec_context.channels}ch")

# Resample to 16kHz mono
resampler = av.audio.resampler.AudioResampler(format='s16', layout='mono', rate=16000)

all_samples = []
for i, frame in enumerate(container.decode(stream)):
    if i % 1000 == 0:
        print(f"Processing frame {i}...")
    if frame is not None:
        frames_to_process = frame if isinstance(frame, list) else [frame]
        for f in frames_to_process:
            resampled = resampler.resample(f)
            if resampled is not None:
                for r in (resampled if isinstance(resampled, list) else [resampled]):
                    samples = r.to_ndarray()
                    all_samples.append(samples.squeeze())

container.close()

audio_data = np.concatenate(all_samples) if len(all_samples) > 0 else np.array([])
print(f"Total samples: {len(audio_data)}, duration: {len(audio_data)/16000:.1f}s")

audio_float = audio_data.astype(np.float32) / 32768.0

print("Loading model (base)...")
model = whisper.load_model('base')
print("Transcribing (this may take a while)...")
result = model.transcribe(audio_float, fp16=False)

with open('transcript_full.txt', 'w', encoding='utf-8') as f:
    f.write(result['text'])

print("Done! Transcript saved.")
print(f"Text length: {len(result['text'])}")
