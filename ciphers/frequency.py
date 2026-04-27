import string
from collections import Counter

# Standard English letter frequency (A-Z)
ENGLISH_FREQ = {
    'A': 0.0817, 'B': 0.0150, 'C': 0.0278, 'D': 0.0425, 'E': 0.1270,
    'F': 0.0223, 'G': 0.0202, 'H': 0.0609, 'I': 0.0697, 'J': 0.0015,
    'K': 0.0077, 'L': 0.0403, 'M': 0.0241, 'N': 0.0675, 'O': 0.0751,
    'P': 0.0193, 'Q': 0.0010, 'R': 0.0599, 'S': 0.0633, 'T': 0.0906,
    'U': 0.0276, 'V': 0.0098, 'W': 0.0236, 'X': 0.0015, 'Y': 0.0197,
    'Z': 0.0007
}

# Common English words for word-recognition scoring (improves short-text ranking)
COMMON_WORDS = {
    'the', 'be', 'to', 'of', 'and', 'a', 'in', 'that', 'have', 'i',
    'it', 'for', 'not', 'on', 'with', 'he', 'as', 'you', 'do', 'at',
    'this', 'but', 'his', 'by', 'from', 'they', 'we', 'say', 'her',
    'she', 'or', 'an', 'will', 'my', 'one', 'all', 'would', 'there',
    'their', 'what', 'so', 'up', 'out', 'if', 'about', 'who', 'get',
    'which', 'go', 'me', 'when', 'make', 'can', 'like', 'time', 'no',
    'just', 'him', 'know', 'take', 'people', 'into', 'year', 'your',
    'good', 'some', 'could', 'them', 'see', 'other', 'than', 'then',
    'now', 'look', 'only', 'come', 'its', 'over', 'think', 'also',
    'back', 'after', 'use', 'two', 'how', 'our', 'work', 'first',
    'well', 'way', 'even', 'new', 'want', 'because', 'any', 'these',
    'give', 'day', 'most', 'us', 'is', 'are', 'was', 'were', 'been',
    'has', 'had', 'did', 'hello', 'world', 'flag', 'key', 'secret',
}

def get_letter_counts(text):
    """Returns a counter of uppercase letters in the text."""
    return Counter(c.upper() for c in text if c.isalpha())

def chi_squared_score(text):
    """Calculates the chi-squared score of the text against English frequency.
    Lower score = more likely to be English.
    Applies a word-recognition bonus to improve accuracy on short texts.
    """
    counts = get_letter_counts(text)
    total_letters = sum(counts.values())

    if total_letters == 0:
        return float('inf')

    score = 0.0
    for letter, expected_freq in ENGLISH_FREQ.items():
        observed = counts.get(letter, 0)
        expected = expected_freq * total_letters
        score += ((observed - expected) ** 2) / expected

    # Word-recognition bonus: subtract points for each recognised English word.
    # This dramatically improves ranking accuracy on short plaintexts.
    words = text.lower().split()
    matched = sum(1 for w in words if w.strip(string.punctuation) in COMMON_WORDS)
    score -= matched * 15.0  # each matched word reduces (improves) the score

    return score

def index_of_coincidence(text):
    """Calculates the Index of Coincidence (IC).
    English text has an IC of ~0.0667.
    """
    counts = get_letter_counts(text)
    n = sum(counts.values())
    if n <= 1:
        return 0
    
    ic = sum(count * (count - 1) for count in counts.values()) / (n * (n - 1))
    return ic

def score_text(text):
    """Returns a simple score based on letter frequency.
    Higher score = more likely to be English.
    """
    counts = get_letter_counts(text)
    total = sum(counts.values())
    if total == 0:
        return 0
    
    score = 0
    for char, count in counts.items():
        score += count * ENGLISH_FREQ.get(char, 0)
    score = score / total

    # Word-recognition bonus: add points for each recognised English word.
    words = text.lower().split()
    matched = sum(1 for w in words if w.strip(string.punctuation) in COMMON_WORDS)
    score += matched * 1.0  # huge bonus for full word matches

    return score
