import re


def tokenize(text):

    text = text.lower()

    words = re.findall(
        r"\b\w+\b",
        text
    )

    return words


def create_embedding(text):

    words = tokenize(text)

    vector = {}

    for word in words:

        vector[word] = (
            vector.get(
                word,
                0
            ) + 1
        )

    return vector