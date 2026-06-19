from ddgs import DDGS


def web_search(query):

    results = []

    try:

        with DDGS() as ddgs:

            for r in ddgs.text(
                query,
                max_results=5
            ):

                results.append(
                    {
                        "title": r.get("title", ""),
                        "body": r.get("body", "")
                    }
                )

    except Exception as e:

        return f"Search Error: {e}"

    return results