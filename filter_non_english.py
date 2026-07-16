"""
This script filters non‑English words from a cleaned text file using NLTK's
English vocabulary list. It reads lines from 'cleaned_lower_stopwords.txt',
tokenizes each line, keeps only valid English words, and writes the result to
'cleaned_english_only.txt'.
"""

import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import words

# Download required NLTK resources
nltk.download('words')
nltk.download('punkt')

# Create a set of lowercase English words for fast lookup
english_vocab = set(w.lower() for w in words.words())

output_lines = []

with open("cleaned_lower_stopwords.txt", "r", encoding="utf-8") as takein:
    for line in takein:
        """
        Process each line by tokenizing it and keeping only tokens that appear
        in the English vocabulary list.
        """
        tokens = word_tokenize(line)

        # Keep only English words
        cleaned = [tok for tok in tokens if tok.lower() in english_vocab]

        output_lines.append(" ".join(cleaned))

with open("cleaned_english_only.txt", "w", encoding="utf-8") as takeout:
    """
    Write the filtered English-only lines to the output file.
    """
    for line in output_lines:
        takeout.write(line + "\n")
