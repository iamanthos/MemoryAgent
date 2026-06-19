from config import llm

from prompts.react_prompt import (
    REACT_PROMPT
)

from agents.memory import (
    get_memory_text
)

from utils.json_parser import (
    parse_json
)


def reasoner_node(state):

    history = get_memory_text()

    prompt = REACT_PROMPT.format(
        history=history,
        query=state["query"],
        observation=state.get(
            "observation",
            ""
        )
    )

    print("\n===== MEMORY =====")
    print(history)

    response = llm.invoke(
        prompt
    )

    print("\n===== REASONER RAW =====")
    print(repr(response.content))

    data = parse_json(
        response.content
    )

    answer = data.get(
        "answer",
        data.get(
            "content",
            ""
        )
    )

    return {

        "history": history,

        "thought": data.get(
            "thought",
            ""
        ),

        "action": data.get(
            "action",
            ""
        ),

        "action_input": data.get(
            "action_input",
            data.get(
                "query",
                ""
            )
        ),

        "answer": answer,

        "iteration": state.get(
            "iteration",
            0
        ) + 1
    }