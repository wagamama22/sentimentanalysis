"""
This script performs sentiment analysis on cleaned English-only text using
NLTK's VADER SentimentIntensityAnalyzer. It reads each line from
'cleaned_english_only.txt', computes sentiment scores, assigns a sentiment
label (positive, negative, neutral), and saves the results to
'vader_output.csv'.
"""

import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
import csv

# Download VADER lexicon
nltk.download('vader_lexicon')

# Initialize VADER sentiment analyzer
sia = SentimentIntensityAnalyzer()

input_file = "cleaned_english_only.txt"
output_file = "vader_output.csv"

rows = []

with open(input_file, "r", encoding="utf-8") as takein:
    """
    Read each cleaned line of text, compute VADER sentiment scores, determine
    the sentiment label, and store the results in a list.
    """
    for line in takein:
        text = line.strip()
        if not text:
            continue

        # Compute VADER sentiment scores
        scores = sia.polarity_scores(text)
        compound = scores["compound"]

        # Assign sentiment label based on compound score
        if compound >= 0.05:
            label = "positive"
        elif compound <= -0.05:
            label = "negative"
        else:
            label = "neutral"

        rows.append([
            text,
            scores["pos"],
            scores["neg"],
            scores["neu"],
            compound,
            label
        ])

with open(output_file, "w", encoding="utf-8", newline="") as takeout:
    """
    Write the sentiment analysis results to a CSV file with appropriate
    column headers.
    """
    writer = csv.writer(takeout)
    writer.writerow(["text", "pos", "neg", "neu", "compound", "label"])
    writer.writerows(rows)

print("Web based sentiment analysis complete. Results saved to vader_output.csv")
