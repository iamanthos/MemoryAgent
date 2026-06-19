from langgraph.graph import (
    StateGraph,
    END
)

from state.agent_state import (
    AgentState
)

from agents.reasoner import (
    reasoner_node
)

from agents.executor import (
    executor_node
)


def should_continue(state):

    if state.get(
        "action"
    ) == "finish":

        return "end"

    if state.get(
        "iteration",
        0
    ) >= 5:

        return "end"

    return "continue"


builder = StateGraph(
    AgentState
)

builder.add_node(
    "reasoner",
    reasoner_node
)

builder.add_node(
    "executor",
    executor_node
)

builder.set_entry_point(
    "reasoner"
)

builder.add_edge(
    "reasoner",
    "executor"
)

builder.add_conditional_edges(
    "executor",
    should_continue,
    {
        "continue": "reasoner",
        "end": END
    }
)

graph = builder.compile()