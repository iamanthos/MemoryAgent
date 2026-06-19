from tools.calculator import (
    calculator
)

from tools.search import (
    web_search
)


def executor_node(state):

    action = state.get(
        "action",
        ""
    )

    print("\n===== THOUGHT =====")
    print(
        state.get(
            "thought",
            ""
        )
    )

    print("\n===== ACTION =====")
    print(action)

    # --------------------
    # FINISH
    # --------------------

    if action == "finish":

        return {
            "answer": state.get(
                "answer",
                ""
            )
        }

    print(
        "\n===== ACTION INPUT ====="
    )

    print(
        state.get(
            "action_input",
            ""
        )
    )

    # --------------------
    # CALCULATOR
    # --------------------

    if action == "calculator":

        result = calculator(
            state["action_input"]
        )

        print(
            "\n===== OBSERVATION ====="
        )

        print(result)

        return {
            "observation": str(
                result
            )
        }

    # --------------------
    # WEB SEARCH
    # --------------------

    if action == "web_search":

        result = web_search(
            state["action_input"]
        )

        print(
            "\n===== OBSERVATION ====="
        )

        print(result)

        return {
            "observation": str(
                result
            )
        }

    return {
        "answer": "No action executed"
    }