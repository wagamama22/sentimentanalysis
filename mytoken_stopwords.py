"""
This script reads text from 'cleaned_final.txt', tokenizes each line,
converts all tokens to lowercase, removes English stopwords using NLTK,
and writes the cleaned output to 'cleaned_lower_stopwords.txt'.
"""

import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# Download required NLTK resources
nltk.download('punkt')
nltk.download('stopwords')

# Load English stopwords into a set for fast lookup
stop_words = set(stopwords.words("english"))

output_lines = []

with open("cleaned_final.txt", "r", encoding="utf-8") as takein:
    """
    Read each line from the fully cleaned text file, tokenize it,
    remove stopwords, convert tokens to lowercase, and store the result.
    """
    for line in takein:
        # Tokenise the line into individual words
        tokens = word_tokenize(line)

        # Lowercase + remove stopwords
        cleaned = [tok.lower() for tok in tokens if tok.lower() not in stop_words]

        output_lines.append(" ".join(cleaned))

with open("cleaned_lower_stopwords.txt", "w", encoding="utf-8") as takeout:
    """
    Write the processed, stopword‑free text to the output file.
    """
    for line in output_lines:
        takeout.write(line + "\n")
