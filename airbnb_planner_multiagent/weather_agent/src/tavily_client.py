import os
from tavily import TavilyClient

_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY",""))

def search(q: str, max_results: int = 5):
    return _client.search(q, max_results=max_results)  # returns {results: [...], ...}
