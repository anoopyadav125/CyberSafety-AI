import pandas as pd
import sounddevice as sd
import queue
import json
from vosk import Model, KaldiRecognizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


# --------------------------
# TEXT MODEL TRAINING
# --------------------------

data = {
    "text": [
        "Your KYC expired click immediately",
        "You won lottery claim now",
        "Your bank account will be blocked",
        "Share OTP immediately",
        "Let's meet tomorrow",
        "Happy birthday bro",
        "Call me later"
    ],
    "label": [1,1,1,1,0,0,0]
}

df = pd.DataFrame(data)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["text"])
y = df["label"]

model_ml = LogisticRegression()
model_ml.fit(X, y)

scam_keywords = ["otp", "bank", "lottery", "urgent", "kyc", "blocked"]


# --------------------------
# ANALYZE FUNCTION
# --------------------------

def analyze_message(message):
    msg_vector = vectorizer.transform([message])
    probability = model_ml.predict_proba(msg_vector)[0][1]
    prediction = model_ml.predict(msg_vector)[0]

    risk_score = round(probability * 100, 2)

    reasons = []
    for word in scam_keywords:
        if word in message.lower():
            reasons.append(f"Contains keyword: {word}")

    if prediction == 1:
        result = "Scam"
    else:
        result = "Safe"

    return {
        "prediction": result,
        "risk_score": risk_score,
        "reasons": reasons if reasons else ["No major scam indicators"]
    }


# --------------------------
# VOICE DETECTION
# --------------------------

def voice_detection():
    print("🎤 Speak now...")

    model_vosk = Model("model")
    recognizer = KaldiRecognizer(model_vosk, 16000)
    q = queue.Queue()

    def callback(indata, frames, time, status):
        q.put(bytes(indata))

    with sd.RawInputStream(samplerate=16000, blocksize=8000,
                           dtype='int16', channels=1,
                           callback=callback):
        while True:
            data = q.get()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                text = result.get("text", "")
                break

    print("You said:", text)
    return analyze_message(text)


# --------------------------
# MAIN MENU
# --------------------------

if __name__ == "__main__":
    print("==== CyberRakshak AI ====")
    print("1. Text Check")
    print("2. Voice Check")

    choice = input("Select option: ")

    if choice == "1":
        msg = input("Enter message: ")
        result = analyze_message(msg)
        print("\nResult:")
        print(result)

    elif choice == "2":
        result = voice_detection()
        print("\nResult:")
        print(result)

    else:
        print("Invalid choice")