import json
import os


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

MEMORY_FILE = os.path.join(
    BASE_DIR,
    "memory",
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

    history = load_memory()

    if assistant and assistant.strip():

        history.append(
            {
                "user": user,
                "assistant": assistant
            }
        )

    os.makedirs(
        os.path.dirname(
            MEMORY_FILE
        ),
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
            indent=4
        )


def get_memory_text():

    history = load_memory()

    if not history:
        return ""

    text = ""

    for item in history[-5:]:

        text += f"""
User: {item['user']}
Assistant: {item['assistant']}

"""

    return text