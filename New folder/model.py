import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle

# Simple phishing dataset
data = {
    "url": [
        "https://google.com",
        "https://github.com",
        "http://free-prize-winner.fake",
        "http://login-bank-verification.xyz",
        "https://secure-paypal.com.fake"
    ],
    "label": [0, 0, 1, 1, 1]  # 0 = safe, 1 = phishing
}

df = pd.DataFrame(data)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["url"])
y = df["label"]

model = LogisticRegression()
model.fit(X, y)

pickle.dump((model, vectorizer), open("phishing_model.pkl", "wb"))

print("✅ Model trained & saved")