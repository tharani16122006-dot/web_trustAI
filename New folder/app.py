from flask import Flask, request, jsonify
import pickle
import re

app = Flask(__name__)

model, vectorizer = pickle.load(open("phishing_model.pkl", "rb"))

def explain_url(url):
    reasons = []
    if "free" in url or "winner" in url:
        reasons.append("Contains suspicious reward keywords")
    if not url.startswith("https"):
        reasons.append("Does not use HTTPS")
    if re.search(r"\.fake|\.xyz", url):
        reasons.append("Untrusted domain extension")
    if len(url) > 60:
        reasons.append("URL length unusually long")
    return reasons or ["No major phishing indicators found"]

@app.route("/analyze", methods=["POST"])
def analyze():
    url = request.json["url"]

    X = vectorizer.transform([url])
    prediction = model.predict(X)[0]
    probability = model.predict_proba(X)[0][1]

    risk = int(probability * 100)

    result = {
        "status": "SAFE" if prediction == 0 else "SPAM",
        "risk": risk,
        "explanation": explain_url(url)
    }

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)