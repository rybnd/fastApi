from pathlib import Path
import os

import redis.asyncio as redis
from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI(title="FastAPI + Redis Cache Demo", version="1.1.0")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")
redis_client = None


@app.on_event("startup")
async def startup():
    global redis_client
    redis_client = redis.from_url(REDIS_URL, encoding="utf-8", decode_responses=True)


@app.on_event("shutdown")
async def shutdown():
    if redis_client is not None:
        await redis_client.close()


@app.get("/", include_in_schema=False)
async def visual_demo():
    return FileResponse(Path(__file__).with_name("demo.html"))


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "fastapi-backend"}


@app.get("/data/{item_id}")
async def get_data(item_id: str):
    cached = await redis_client.get(item_id)
    if cached is not None:
        return {"source": "cache", "data": cached}

    # This demo generates a value and caches it; it does not query a database.
    data = f"Processed-Data-{item_id}"
    await redis_client.setex(item_id, 60, data)
    return {"source": "generated", "data": data}
