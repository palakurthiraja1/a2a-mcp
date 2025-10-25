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
    # split into two searches; feel free to enrich
    hotel_q = f"best hotel areas or well-reviewed hotels for {q}"
    poi_q   = f"top attractions near city center for {q}"

    hotel_hits = search(hotel_q, max_results=5).get("results",[])
    poi_hits   = search(poi_q,   max_results=5).get("results",[])

    def pack(hits):
        urls, bullets = [], []
        for r in hits:
            urls.append(r.get("url"))
            bullets.append(f"- {r.get('title','')} :: {r.get('content','')[:400]}")
        return urls, bullets

    hotel_urls, hotel_docs = pack(hotel_hits)
    poi_urls,   poi_docs   = pack(poi_hits)

    prompt = f"""You are a travel planner.
User query: "{q}"

From the hotel notes:
{chr(10).join(hotel_docs)}

From the attractions notes:
{chr(10).join(poi_docs)}

Produce:
1) 1–2 suggested areas/hotels with reasons.
2) 2–3 nearby attractions (with walking/short transit hints).
3) A short 1-day plan.
Keep it tight. End with 'Sources:' and list a few URLs.
"""
    answer = complete(prompt)
    return {"content": answer, "sources": list(dict.fromkeys(hotel_urls + poi_urls))[:5]}
