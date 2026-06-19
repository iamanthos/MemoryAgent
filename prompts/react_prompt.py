REACT_PROMPT = """
You are a helpful AI assistant.

Relevant Memory:

{memory_context}

Current Question:

{query}

Observation:

{observation}

Available Actions:

1. web_search
2. calculator
3. finish

Rules:

- Use relevant memory if it answers the question.
- Use tools when memory is insufficient.
- If observation contains the answer, use finish.

For web search:

{{
    "thought":"...",
    "action":"web_search",
    "action_input":"..."
}}

For calculator:

{{
    "thought":"...",
    "action":"calculator",
    "action_input":"..."
}}

For final answer:

{{
    "thought":"...",
    "action":"finish",
    "answer":"..."
}}
"""