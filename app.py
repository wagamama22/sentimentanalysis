from flask import Flask, render_template, request
import pandas as pd
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

nltk.download('vader_lexicon')
sia = SentimentIntensityAnalyzer()

app = Flask(__name__)

# Load CSV once at startup
df = pd.read_csv("vader_output.csv")

@app.route("/", methods=["GET", "POST"])
def index():
    rows = df.to_dict(orient="records")

    live_enabled = False
    live_result = None

    if request.method == "POST":
        if "enable_live" in request.form:
            live_enabled = True

        if "analyze_live" in request.form:
            live_enabled = True
            user_text = request.form.get("live_text", "")
            scores = sia.polarity_scores(user_text)

            compound = scores["compound"]
            if compound >= 0.05:
                label = "positive"
            elif compound <= -0.05:
                label = "negative"
            else:
                label = "neutral"

            live_result = {
                "text": user_text,
                "pos": scores["pos"],
                "neg": scores["neg"],
                "neu": scores["neu"],
                "compound": compound,
                "label": label
            }

    return render_template(
        "index.html",
        rows=rows,
        live_enabled=live_enabled,
        live_result=live_result
    )

if __name__ == "__main__":
    app.run(debug=True)
