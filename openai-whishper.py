import whisper
import torch
import sounddevice as sd
import numpy as np
from transformers import MarianMTModel, MarianTokenizer

# Load Whisper ASR Model
whisper_model = whisper.load_model("small")  # Can use "base", "medium", or "large"

# Load MarianMT Translation Model (English to Hindi)
model_name = "Helsinki-NLP/opus-mt-en-hi"
tokenizer = MarianTokenizer.from_pretrained(model_name)
translation_model = MarianMTModel.from_pretrained(model_name)

# Audio Recording Parameters
SAMPLE_RATE = 16000  # Whisper uses 16kHz
DURATION = 5  # Each recording chunk (in seconds)

def record_audio(duration, sample_rate):

    print("\n🎤 Recording audio...")
    audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype=np.float32)
    sd.wait()  # Wait until recording is finished
    return np.squeeze(audio)

def transcribe_audio(audio):

    audio = whisper.pad_or_trim(audio)  # Ensure proper input format
    mel = whisper.log_mel_spectrogram(audio).to(whisper_model.device)
    options = whisper.DecodingOptions(language="en", fp16=False)
    result = whisper_model.decode(mel, options)
    return result.text

def translate_text(text):
    """Translates English text to Hindi using MarianMT."""
    inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True)
    with torch.no_grad():
        translated_tokens = translation_model.generate(**inputs)
    translated_text = tokenizer.decode(translated_tokens[0], skip_special_tokens=True)
    return translated_text

def main():
    """Main loop to continuously process live audio."""
    print("🎧 Live Speech Translation Started (English → Hindi) 🎧")
    while True:
        try:
            # 1. Record audio
            audio_data = record_audio(DURATION, SAMPLE_RATE)

            # 2. Convert speech to text (English)
            english_text = transcribe_audio(audio_data)
            print(f"\n🗣 English: {english_text}")

            if english_text.strip():  # If text is not empty
                # 3. Translate to Hindi
                hindi_translation = translate_text(english_text)
                print(f"🔄 Hindi: {hindi_translation}")

        except KeyboardInterrupt:
            print("\n🛑 Translation Stopped.")
            break

# Run the live translation
if __name__ == "__main__":
    main()
