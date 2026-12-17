"""Manual sequential benchmark. Requires running local Ollama and installed models."""
import argparse
import asyncio
import json
import time
from office.model_gateway import gateway
from office.resource_guard import snapshot

async def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--model",choices=["qwen3:4b","qwen3:8b"],required=True)
    args=parser.parse_args()
    before=snapshot()
    start=time.monotonic()
    answer=await gateway.chat(args.model,[{"role":"user","content":"Türkçe yanıtla. 120 TL maliyetli bir ürün 180 TL'ye satılırsa komisyon ve vergi hariç brüt kârı ve satış marjını hesapla."}])
    print(json.dumps({"model":args.model,"elapsed_seconds":round(time.monotonic()-start,2),"answer":answer,"before":before,"after":snapshot()},ensure_ascii=False,indent=2))

if __name__=="__main__":
    asyncio.run(main())
