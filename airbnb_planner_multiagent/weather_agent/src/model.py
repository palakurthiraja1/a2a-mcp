import os
from langchain_nvidia_ai_endpoints import ChatNVIDIA

def make_llm():
    return ChatNVIDIA(
        model=os.getenv("NVIDIA_MODEL", "meta/llama-3.3-70b-instruct"),
        api_key=os.getenv("NVIDIA_API_KEY", ""),
        temperature=float(os.getenv("TEMPERATURE","0.2")),
        top_p=float(os.getenv("TOP_P","0.7")),
        max_tokens=int(os.getenv("MAX_TOKENS","1024")),
    )

def complete(prompt: str) -> str:
    llm = make_llm()
    chunks = []
    for c in llm.stream([{"role":"user","content":prompt}]):
        chunks.append(c.content or "")
    return "".join(chunks)
