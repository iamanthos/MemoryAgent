from typing import TypedDict


class AgentState(TypedDict, total=False):

    query: str

    history: str

    thought: str

    action: str

    action_input: str

    observation: str

    answer: str

    iteration: int