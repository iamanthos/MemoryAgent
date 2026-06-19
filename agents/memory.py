import json
import os

from utils.vector_store import (
    save_vector
)


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

MEMORY_DIR = os.path.join(
    BASE_DIR,
    "memory"
)

MEMORY_FILE = os.path.join(
    MEMORY_DIR,
    "conversation.json"
)


def load_memory():

    if not os.path.exists(
        MEMORY_FILE
    ):
        return []

    try:

        with open(
            MEMORY_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    except:

        return []


def save_memory(
    user,
    assistant
):

    if not assistant:
        return

    if assistant.strip() == "":
        return

    history = load_memory()

    history.append(
        {
            "user": user,
            "assistant": assistant
        }
    )

    os.makedirs(
        MEMORY_DIR,
        exist_ok=True
    )

    with open(
        MEMORY_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            history,
            f,
            indent=4,
            ensure_ascii=False
        )

    save_vector(
        user,
        assistant
    )


def get_memory_text():

    history = load_memory()

    if not history:
        return ""

    text = ""

    for item in history[-5:]:

        text += (
            f"User: {item['user']}\n"
            f"Assistant: {item['assistant']}\n\n"
        )

    return text