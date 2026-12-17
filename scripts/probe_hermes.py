import asyncio
import json
from office.hermes_adapter import probe
if __name__=="__main__":
    print(json.dumps(asyncio.run(probe()),ensure_ascii=False))
