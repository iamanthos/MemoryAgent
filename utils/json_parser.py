import json


def parse_json(text):

    text = text.strip()

    try:

        return json.loads(text)

    except:

        pass

    # Missing final brace

    if text.startswith("{") and not text.endswith("}"):

        try:

            return json.loads(
                text + "}"
            )

        except:

            pass

    # Missing final quote and brace

    if text.startswith("{"):

        try:

            return json.loads(
                text + "\"}"
            )

        except:

            pass

    return {
        "action": "finish",
        "answer": "Unable to parse model response"
    }