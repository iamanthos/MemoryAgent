from graphs.memory_graph import (
    graph
)

from agents.memory import (
    save_memory
)

query = input(
    "Enter your question: "
)

result = graph.invoke(
    {
        "query": query,
        "iteration": 0
    }
)

answer = result.get(
    "answer",
    "No answer generated"
)

save_memory(
    query,
    answer
)

print("\n===== FINAL ANSWER =====")
print(answer)