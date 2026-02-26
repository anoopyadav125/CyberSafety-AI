import sounddevice as sd
import queue
import json
from vosk import Model, KaldiRecognizer

# Simple Scam Keyword List
scam_words = ["otp", "kyc", "lottery", "bank", "urgent", "account blocked"]

# Load Model
model = Model("model")
recognizer = KaldiRecognizer(model, 16000)

q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(bytes(indata))

print("🎤 Speak now...")

with sd.RawInputStream(samplerate=16000, blocksize=8000,
                       dtype='int16', channels=1,
                       callback=callback):
    while True:
        data = q.get()
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            text = result.get("text", "")
            
            print("You said:", text)

            if any(word in text.lower() for word in scam_words):
                print("⚠️ Scam Detected!")
            else:
                print("✅ Safe Message")
            break