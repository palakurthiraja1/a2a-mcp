import argparse, uvicorn
from .agent import app

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--host", default="0.0.0.0")
    p.add_argument("--port", default=10001, type=int)
    args = p.parse_args()
    uvicorn.run(app, host=args.host, port=args.port, log_level="info")
