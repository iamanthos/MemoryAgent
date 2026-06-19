REACT_PROMPT = """
You are a helpful AI assistant.

Conversation History:

{history}

Current User Question:

{query}

Observation:

{observation}

Available Actions:

1. web_search
2. calculator
3. finish

Rules:

- Use memory when possible.
- Use tools if needed.
- If observation already answers the question, use finish.

Return ONLY JSON.
"""