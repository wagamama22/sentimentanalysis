import csv
import re

# Extract the "text" column from the CSV and save each tweet to tweets.txt
with open("Coachella-2015-2-DFE.csv", "r", encoding="utf-8") as takein, \
     open("tweets.txt", "w", encoding="utf-8") as takeout:

    reader = csv.DictReader(takein)

    for row in reader:
        takeout.write(row["text"] + "\n")


def clean_tweet(text):
    """
    Clean a tweet by removing URLs, mentions, hashtags, emojis, and extra spaces.

    Parameters:
        text (str): The raw tweet text.

    Returns:
        str: The cleaned tweet with unwanted elements removed.
    """
    if not isinstance(text, str):
        return ""

    # Remove URLs
    text = re.sub(r"http\S+|www\S+|https\S+", "", text)

    # Remove mentions (@username)
    text = re.sub(r"@\w+", "", text)

    # Remove hashtags (#word)
    text = re.sub(r"#\w+", "", text)

    # Remove emojis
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
    text = emoji_pattern.sub("", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text


# --- Read tweets.txt and clean it ---
cleaned_lines = []

with open("tweets.txt", "r", encoding="utf-8") as takein:
    for line in takein:
        cleaned_lines.append(clean_tweet(line))


# --- Save cleaned tweets ---
with open("cleaned_tweets.txt", "w", encoding="utf-8") as takeout:
    for line in cleaned_lines:
        takeout.write(line + "\n")


def remove_mentions(text):
    """
    Remove @mentions from a line of text and clean up extra spaces.

    Parameters:
        text (str): The input text containing possible mentions.

    Returns:
        str: The text with all @mentions removed.
    """
    # Remove @username patterns
    text = re.sub(r"@\w+", "", text)

    # Remove extra spaces left behind
    text = re.sub(r"\s+", " ", text).strip()

    return text


cleaned_lines = []

# Read the existing cleaned file
with open("cleaned_tweets.txt", "r", encoding="utf-8") as takein:
    for line in takein:
        cleaned_lines.append(remove_mentions(line))


# Save the new file without mentions
with open("retweets.txt", "w", encoding="utf-8") as takeout:
    for line in cleaned_lines:
        takeout.write(line + "\n")
