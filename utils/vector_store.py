import json
import os

from utils.embeddings import (
    create_embedding
)

from utils.similarity import (
    cosine_similarity
)


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

VECTOR_FILE = os.path.join(
    BASE_DIR,
    "memory",
    "vector_store.json"
)


def load_vectors():

    if not os.path.exists(
        VECTOR_FILE
    ):
        return []

    try:

        with open(
            VECTOR_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    except:

        return []


def save_vector(
    user,
    assistant
):

    text = f"""
    User: {user}
    Assistant: {assistant}
    """

    embedding = create_embedding(
        text
    )

    vectors = load_vectors()

    vectors.append(
        {
            "text": text,
            "embedding": embedding
        }
    )

    with open(
        VECTOR_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            vectors,
            f,
            indent=4
        )


def search_memory(
    query,
    top_k=3
):

    vectors = load_vectors()

    query_embedding = create_embedding(
        query
    )

    scored = []

    for item in vectors:

        score = cosine_similarity(
            query_embedding,
            item["embedding"]
        )

        scored.append(
            (
                score,
                item["text"]
            )
        )

    scored.sort(
        reverse=True,
        key=lambda x: x[0]
    )

    results = []

    for score, text in scored[:top_k]:

        results.append(
            text
        )

    return results