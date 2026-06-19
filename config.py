from langchain_openai import ChatOpenAI

BASE_URL = "http://127.0.0.1:8080/v1"

llm = ChatOpenAI(
    model="qwen3",
    base_url=BASE_URL,
    api_key="dummy",
    temperature=0,
    max_tokens=200
)