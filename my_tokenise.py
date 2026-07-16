"""
This script performs advanced token‑level cleaning on tweet text. It removes
URLs, mojibake (corrupted Unicode), emojis, mentions, hashtags, numbers, and
punctuation‑only tokens. It reads from 'cleared_retweets.txt', cleans each line,
and writes the final output to 'cleaned_final.txt'.
"""

import re
import nltk
from nltk.tokenize import word_tokenize
import string

# Download tokenizer
nltk.download('punkt')

# Regex for URLs
url_pattern = re.compile(r"http\S+|www\S+|https\S+", re.IGNORECASE)

# Regex for mojibake / corrupted unicode
mojibake_pattern = re.compile(r"[^\x00-\x7F]+")

# Emoji pattern
emoji_pattern = re.compile(
    "[" 
    "\U0001F600-\U0001F64F"  # emoticons
    "\U0001F300-\U0001F5FF"  # symbols & pictographs
    "\U0001F680-\U0001F6FF"  # transport & map symbols
    "\U0001F1E0-\U0001F1FF"  # flags
    "\U00002700-\U000027BF"  # dingbats
    "\U000024C2-\U0001F251"
    "]+",
    flags=re.UNICODE
)

def clean_tokens(tokens):
    """
    Clean a list of tokens by removing URLs, mojibake, emojis, mentions,
    hashtags, numbers, and punctuation-only tokens.

    Parameters:
        tokens (list[str]): A list of tokenized words from a tweet.

    Returns:
        list[str]: A filtered list containing only valid, meaningful tokens.
    """
    cleaned = []
    for tok in tokens:

        # Remove URLs
        if url_pattern.search(tok):
            continue

        # Remove mojibake / corrupted unicode
        if mojibake_pattern.search(tok):
            continue

        # Remove emojis
        if emoji_pattern.search(tok):
            continue

        # Remove mentions
        if tok.startswith("@"):
            continue

        # Remove hashtags
        if tok.startswith("#"):
            continue

        # Remove numbers
        if tok.isdigit():
            continue

        # Remove punctuation-only tokens
        if all(ch in string.punctuation for ch in tok):
            continue

        cleaned.append(tok)

    return cleaned


output_lines = []

with open("cleared_retweets.txt", "r", encoding="utf-8") as takein:
    """
    Read each line from the intermediate cleaned file, tokenize it, apply
    token-level cleaning, and store the cleaned output.
    """
    for line in takein:
        tokens = word_tokenize(line)
        cleaned = clean_tokens(tokens)
        output_lines.append(" ".join(cleaned))


with open("cleaned_final.txt", "w", encoding="utf-8") as takeout:
    """
    Write the fully cleaned text to the final output file.
    """
    for line in output_lines:
        takeout.write(line + "\n")
