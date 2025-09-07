import whisper
from vosk import Model, KaldiRecognizer
import wave
import time
whisper_model = whisper.load_model("small")
vosk_model = Model("Z:/voskP/model/vosk-model-small-en-us-0.15")

def whisper_latency():
    start_time = time.time()
    result = whisper_model.transcribe("test_audio.wav")
    end_time = time.time()
    return end_time - start_time

def vosk_latency():
    wf = wave.open("test_audio.wav", "rb")
    rec = KaldiRecognizer(vosk_model, wf.getframerate())
    start_time = time.time()
    while True:
        data = wf.readframes(4000)
        if len(data) == 0:
            break
        rec.AcceptWaveform(data)
    end_time = time.time()
    return end_time - start_time

print(f"Whisper Latency: {whisper_latency():.2f} sec")
print(f"Vosk Latency: {vosk_latency():.2f} sec")
