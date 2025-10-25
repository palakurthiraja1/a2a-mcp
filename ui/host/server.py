from fastapi import FastAPI
from ui.host.registry import AGENTS
import httpx

app = FastAPI()

def route_agent(user_text: str) -> str:
    t = user_text.lower()
    if any(k in t for k in ["weather", "forecast", "temp", "rain"]):
        return AGENTS["weather"]
    if any(k in t for k in ["trip", "hotel", "itinerary", "attraction", "travel"]):
        return AGENTS["trip"]
    # default to trip (or call host-side llm)
    return AGENTS["trip"]

@app.post("/api/ask")
async def ask(payload: dict):
    q = payload.get("query","").strip()
    agent_url = route_agent(q)

    async with httpx.AsyncClient(timeout=60) as client:
        # 1) ask for card (optional; useful for UI)
        card = (await client.get(f"{agent_url}/a2a/card")).json()
        # 2) send task
        res = (await client.post(f"{agent_url}/a2a/handle", json={"query": q})).json()

    return {"agent": card, "answer": res}
