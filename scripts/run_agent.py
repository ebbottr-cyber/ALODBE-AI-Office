import argparse
import asyncio
import json
from office.runner import run_task

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--agent", default="director")
    parser.add_argument("--model", default="qwen3:4b")
    parser.add_argument("prompt")
    args = parser.parse_args()
    print(json.dumps(asyncio.run(run_task(args.agent,args.prompt,args.model)),ensure_ascii=False))

if __name__ == "__main__":
    main()
