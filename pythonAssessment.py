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
        return ""

    words = re.findall(r"\b\w+\b", text.lower())

    counts = {}

    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    most_common = ""
    highest = 0

    for word in counts:
        if counts[word] > highest:
            highest = counts[word]
            most_common = word

    return most_common


def calculate_average_word_length(text):
    words = re.findall(r"\b\w+\b", text)

    if len(words) == 0:
        return 0

    total = 0

    for word in words:
        total += len(word)

    return total / len(words)


def count_paragraphs(text):
    if text.strip() == "":
        return 0

    paragraphs = text.strip().split("\n\n")

    return len(paragraphs)


def count_sentences(text):
    count = 0

    for char in text:
        if char == "." or char == "!" or char == "?":
            count += 1

    return count


counter = 0

while counter < 1:
    counter += 1


if counter == 1:
    status = True
else:
    status = False