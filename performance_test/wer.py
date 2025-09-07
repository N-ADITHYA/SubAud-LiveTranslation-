import whisper
from vosk import Model, KaldiRecognizer
import wave
import json
from jiwer import wer

whisper_model = whisper.load_model("small")
vosk_model = Model("Z:/voskP/model/vosk-model-small-en-us-0.15")  # Download from Vosk's website


whisper_result = whisper_model.transcribe("Z:/voskP/performance_test/test_audio.wav")["text"]

wf = wave.open("Z:/voskP/performance_test/test_audio.wav", "rb")
rec = KaldiRecognizer(vosk_model, wf.getframerate())
vosk_text = ""
while True:
    data = wf.readframes(4000)
    if len(data) == 0:
        break
    if rec.AcceptWaveform(data):
        vosk_text = json.loads(rec.Result())["text"]

reference_text = "Hello, how are you doing today?"  # Actual spoken words
whisper_wer = wer(reference_text, whisper_result)
vosk_wer = wer(reference_text, vosk_text)

print(f"Whisper WER: {whisper_wer:.2f}")
print(f"Vosk WER: {vosk_wer:.2f}")
