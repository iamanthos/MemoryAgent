from config import llm

from prompts.react_prompt import (
    REACT_PROMPT
)

from utils.json_parser import (
    parse_json
)

from utils.vector_store import (
    search_memory
)


def reasoner_node(state):

    memories = search_memory(
        state["query"]
    )

    memory_context = "\n\n".join(
        memories
    )

    print(
        "\n===== RETRIEVED MEMORIES ====="
    )

    print(memory_context)

    prompt = REACT_PROMPT.format(
        memory_context=memory_context,
        query=state["query"],
        observation=state.get(
            "observation",
            ""
        )
    )

    response = llm.invoke(
        prompt
    )

    print(
        "\n===== REASONER RAW ====="
    )

    print(
        repr(
            response.content
        )
    )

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

        "memory_context": memory_context,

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