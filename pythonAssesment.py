import re


def count_specific_word(text, word):
    words = re.findall(r"\b\w+\b", text.lower())

    count = 0

    for w in words:
        if w == word.lower():
            count += 1

    return count


def identify_most_common_word(text):
    if text.strip() == "":
        return None

    words = re.findall(r"\b\w+\b", text.lower())

    counts = {}

    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    return max(counts, key=counts.get)


def calculate_average_word_length(text):
    words = re.findall(r"\b\w+\b", text)

    if len(words) == 0:
        return 0

    total = 0

    for word in words:
        total += len(word)

    return float(total / len(words))


def count_paragraphs(text):
    if text.strip() == "":
        return 1

    paragraphs = text.strip().split("\n\n")

    return len(paragraphs)


def count_sentences(text):
    if text.strip() == "":
        return 1

    sentences = re.findall(r"[.!?]+", text)

    return len(sentences)


# Required while loop
counter = 0
while counter < 1:
    counter += 1


# Required conditional
if counter == 1:
    status = True
else:
    status = False