import whisper
import av
import numpy as np

audio_path = r'C:\Users\wangzengzeng\.openclaw\media\outbound\f03e2245-9d68-4d32-8d56-404125a6679c.mp3'

# Load audio using av
container = av.open(audio_path)
stream = container.streams.audio[0]
print(f"Audio stream: {stream.codec_context.sample_rate}Hz, {stream.codec_context.channels}ch")

# Resample to 16kHz mono
resampler = av.audio.resampler.AudioResampler(format='s16', layout='mono', rate=16000)

all_samples = []
for frame in container.decode(stream):
    if frame is not None:
        # Handle both frame and list of frames from resampler
        frames_to_process = frame if isinstance(frame, list) else [frame]
        for f in frames_to_process:
            resampled = resampler.resample(f)
            if resampled is not None:
                samples = resampled[0].to_ndarray()
                all_samples.append(samples.squeeze())

container.close()

# Concatenate all samples
if len(all_samples) > 0:
    audio_data = np.concatenate(all_samples)
else:
    audio_data = np.array([])

print(f"Total samples: {len(audio_data)}")

# Convert to float32
audio_float = audio_data.astype(np.float32) / 32768.0
print(f"Audio shape: {audio_float.shape}, duration: {len(audio_float)/16000:.1f}s")

# Load model and transcribe
model = whisper.load_model('tiny')
result = model.transcribe(audio_float, fp16=False)
print(result['text'])
