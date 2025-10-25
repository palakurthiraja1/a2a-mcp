from fastapi import FastAPI
from pydantic import BaseModel
from .skills import AGENT_CARD
from .tavily_client import search
from .model import complete

app = FastAPI()

class Task(BaseModel):
    query: str
    params: dict | None = None

@app.get("/a2a/card")
def card():
    return AGENT_CARD

@app.post("/a2a/handle")
def handle(task: Task):
    q = task.query.strip()
    # naive query rewrite for better recall
    tquery = f"current weather and short forecast for {q}"
    hits = search(tquery, max_results=5)
    docs = []
    urls = []
    for r in hits.get("results", []):
        docs.append(f"- {r.get('title','')} :: {r.get('content','')[:400]}")
        urls.append(r.get("url"))
    prompt = f"""You are a weather summarizer.
Use the bullet points (titles + excerpts) to answer:
{chr(10).join(docs)}

Write a concise answer including any temperatures/dates you can infer.
Then list 2-3 sources as URLs.
User asked: "{q}"
"""
    answer = complete(prompt)
    return {"content": answer, "sources": urls[:3]}
