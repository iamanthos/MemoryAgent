import math


def cosine_similarity(
    vec1,
    vec2
):

    common = set(
        vec1.keys()
    ) & set(
        vec2.keys()
    )

    dot = sum(
        vec1[word] * vec2[word]
        for word in common
    )

    mag1 = math.sqrt(
        sum(
            value * value
            for value in vec1.values()
        )
    )

    mag2 = math.sqrt(
        sum(
            value * value
            for value in vec2.values()
        )
    )

    if mag1 == 0 or mag2 == 0:
        return 0

    return dot / (
        mag1 * mag2
    )