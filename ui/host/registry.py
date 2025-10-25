import os

AGENTS = {
    "weather": os.getenv("WEA_AGENT_URL", "http://weather_agent:10001"),
    "trip":    os.getenv("AIR_AGENT_URL", "http://trip_agent:10002"),
}
