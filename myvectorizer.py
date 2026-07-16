"""
This script reads cleaned English-only text from 'cleaned_english_only.txt',
applies TF-IDF vectorization using scikit-learn, prints summary statistics,
and optionally saves the vocabulary and TF-IDF matrix for later use.
"""

from sklearn.feature_extraction.text import TfidfVectorizer

# Read cleaned text file
with open("cleaned_english_only.txt", "r", encoding="utf-8") as takein:
    """
    Load each non-empty line from the cleaned text file and treat each line
    as a separate document for TF-IDF vectorization.
    """
    documents = [line.strip() for line in takein if line.strip()]

# Create TF-IDF vectorizer
vectorizer = TfidfVectorizer()

# Fit and transform the documents
tfidf_matrix = vectorizer.fit_transform(documents)

# Print basic info
print("Number of documents:", len(documents))
print("Vocabulary size:", len(vectorizer.vocabulary_))
print("TF-IDF matrix shape:", tfidf_matrix.shape)

# OPTIONAL: Save vocabulary
with open("tfidf_vocabulary.txt", "w", encoding="utf-8") as vocab_file:
    """
    Save the extracted vocabulary (unique words) to a text file,
    one word per line.
    """
    for word in vectorizer.get_feature_names_out():
        vocab_file.write(word + "\n")


