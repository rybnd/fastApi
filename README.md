# FastAPI + Redis Cache Demo

A FastAPI endpoint generates a demo value on a cache miss and stores it in Redis for 60 seconds.

## Run locally

1. Start Redis with `redis-server`.
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. From the repository root, run `uvicorn app.main:app --reload`.
4. Open [http://localhost:8000](http://localhost:8000) for the visual cache demo or [http://localhost:8000/docs](http://localhost:8000/docs) for Swagger UI.

Enter a key and request it twice. The first call returns `source: generated`; the second returns `source: cache`. The page shows actual JSON responses, browser-measured latency, hit/miss totals, and session hit rate.

**This project does not query a database.** Cache misses generate `Processed-Data-<key>`; this is a focused Redis behavior demo, not a production data service.


## Hosted cache walkthrough

[Open the browser-side cache simulation](https://rybnd.github.io/fastApi/). Request the same key twice to see generated → cache, then expire it and request again. This GitHub Pages simulation mirrors the API's 60-second behavior, but does not measure Redis. Run the local FastAPI page described above to exercise the actual Redis backend.
