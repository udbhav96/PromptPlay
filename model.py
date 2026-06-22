from langchain_ollama import ChatOllama


def get_llm():
    return ChatOllama(
        model="qwen3:latest",
        temperature=0.7,
    )