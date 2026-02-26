import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Sample Data
data = {
    "text": [
        "Your KYC expired, click this link immediately",
        "You won a lottery of 5 lakh rupees",
        "Urgent: Your bank account will be blocked",
        "Let's meet tomorrow",
        "Happy birthday bro",
        "Call me when you are free"
    ],
    "label": [1, 1, 1, 0, 0, 0]
}

df = pd.DataFrame(data)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["text"])
y = df["label"]

model = LogisticRegression()
model.fit(X, y)

def predict_message(message):
    msg_vector = vectorizer.transform([message])
    prediction = model.predict(msg_vector)[0]
    probability = model.predict_proba(msg_vector)[0][1]

    if prediction == 1:
        print(f"⚠️ Scam Detected! Confidence: {round(probability*100,2)}%")
    else:
        print(f"✅ Safe Message Confidence: {round((1-probability)*100,2)}%")

while True:
    user_input = input("Enter message (or type exit): ")
    if user_input.lower() == "exit":
        break
    predict_message(user_input)