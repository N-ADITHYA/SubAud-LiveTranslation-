import vosk
import json
import pyaudio
import websocket

# Load Vosk model
model = vosk.Model("model")
recognizer = vosk.KaldiRecognizer(model, 16000)

# Set up microphone input
audio = pyaudio.PyAudio()
stream = audio.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=8000, input_device_index=1)

# Connect to WebSocket server
ws = websocket.WebSocket()
ws.connect("ws://localhost:8000/ws")

print("🎤 Speak in English...")

while True:
    data = stream.read(4000, exception_on_overflow=False)
    if recognizer.AcceptWaveform(data):
        result = json.loads(recognizer.Result())
        text = result["text"]
        if text:
            print(f"Recognized: {text}")
            ws.send(text)  # Send text to WebSocket for translation
