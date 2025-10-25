FROM python:3.12-slim
WORKDIR /app
COPY airbnb_planner_multiagent/trip_planner_agent/pyproject.toml /app/
RUN pip install --no-cache-dir fastapi uvicorn pydantic tavily-python langchain-nvidia-ai-endpoints
COPY airbnb_planner_multiagent/trip_planner_agent/src /app/src
EXPOSE 10002
CMD ["python", "-m", "src.__main__", "--host", "0.0.0.0", "--port", "10002"]
