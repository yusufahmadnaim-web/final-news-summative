import re
from collections import Counter

# -----------------------------
# 1. READ FILE INTO STRING
# -----------------------------
with open("news_article.txt", "r", encoding="utf-8") as file:
    text = file.read()


# -----------------------------
# 2. COUNT SPECIFIC WORD
# -----------------------------
def count_specific_word(text, word):
    words = re.findall(r'\b\w+\b', text.lower())
    target = word.lower()

    count = 0
    for w in words:   # required FOR loop
        if w == target:
            count += 1

    return count


# -----------------------------
# 3. MOST COMMON WORD
# -----------------------------
def identify_most_common_word(text):
    if text.strip() == "":
        return None  # REQUIRED EDGE CASE

    words = re.findall(r'\b\w+\b', text.lower())

    if len(words) == 0:
        return None

    freq = Counter(words)
    return freq.most_common(1)[0][0]


# -----------------------------
# 4. AVERAGE WORD LENGTH
# -----------------------------
def calculate_average_word_length(text):
    if text.strip() == "":
        return 0.0

    words = re.findall(r'\b\w+\b', text)

    if len(words) == 0:
        return 0.0

    total = 0
    i = 0

    while i < len(words):   # required WHILE loop
        total += len(words[i])
        i += 1

    return total / len(words)


# -----------------------------
# 5. COUNT PARAGRAPHS
# -----------------------------
def count_paragraphs(text):
    if text.strip() == "":
        return 1  # REQUIRED EDGE CASE

    paragraphs = text.split("\n")

    count = 0
    for p in paragraphs:
        if p.strip() != "":
            count += 1

    return count if count > 0 else 1


# -----------------------------
# 6. COUNT SENTENCES
# -----------------------------
def count_sentences(text):
    if text.strip() == "":
        return 1  # REQUIRED EDGE CASE

    sentences = re.split(r'[.!?]+', text)

    count = 0
    for s in sentences:
        if s.strip() != "":
            count += 1

    return count if count > 0 else 1


# -----------------------------
# DISPLAY RESULTS
# -----------------------------
print("Specific word count:", count_specific_word(text, "the"))
print("Most common word:", identify_most_common_word(text))
print("Average word length:", calculate_average_word_length(text))
print("Paragraphs:", count_paragraphs(text))
print("Sentences:", count_sentences(text))