# GNTM Vote Tool Scraper

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class ScrapeRequest(BaseModel):
    trigger: Optional[str] = None


from datetime import datetime

next_scrape_time: Optional[datetime] = None

@app.post("/scrape")
def trigger_scrape(req: ScrapeRequest):
    # TODO: Implement scraping logic here
    # For now, just return a placeholder
    return {"status": "Scraper triggered", "trigger": req.trigger}

class NextRunRequest(BaseModel):
    nextRun: str  # ISO datetime string

@app.post("/scrape/next-run")
def set_next_run(req: NextRunRequest):
    global next_scrape_time
    try:
        next_scrape_time = datetime.fromisoformat(req.nextRun)
        return {"status": "Next scrape time set", "nextRun": req.nextRun}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/scrape/next-run")
def get_next_run():
    if next_scrape_time:
        return {"nextRun": next_scrape_time.isoformat()}
    return {"nextRun": None}

@app.get("/health")
def health():
    return {"status": "ok"}

# To run: uvicorn main:app --host 0.0.0.0 --port 8000
