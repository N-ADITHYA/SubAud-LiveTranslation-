import sounddevice as sd
import wave
import numpy as np

# Audio settings
SAMPLE_RATE = 16000  # Whisper & Vosk require 16kHz
DURATION = 5  # Seconds

print("🎤 Recording... Speak now!")
audio = sd.rec(int(SAMPLE_RATE * DURATION), samplerate=SAMPLE_RATE, channels=1, dtype=np.int16)
sd.wait()
print("✅ Recording Complete!")

# Save as WAV file
filename = "test_audio.wav"
with wave.open(filename, "wb") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)  # 16-bit audio
    wf.setframerate(SAMPLE_RATE)
    wf.writeframes(audio.tobytes())

print(f"🎵 Audio saved as {filename}")
