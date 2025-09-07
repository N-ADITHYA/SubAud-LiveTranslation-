import vosk
import sys
import json
import pyaudio
import argostranslate.translate

# Load Vosk model
model_path = "Z:/voskP/model/vosk-model-small-en-us-0.15"
model = vosk.Model(model_path)

# Initialize microphone
recognizer = vosk.KaldiRecognizer(model, 16000)
mic = pyaudio.PyAudio()
stream = mic.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=8192)
stream.start_stream()

print("🎤 Speak in English... (Press Ctrl+C to stop)")

try:
    while True:
        data = stream.read(4096, exception_on_overflow=False)
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            english_text = result["text"]
            if english_text.strip():
                hindi_text = argostranslate.translate.translate(english_text, "en", "hi")
                print(f"🗣 English: {english_text}")
                print(f"📝 Hindi: {hindi_text}\n")
except KeyboardInterrupt:
    print("Translation stopped.")
    stream.stop_stream()
    stream.close()
    mic.terminate()
    sys.exit()
