import asyncio
import logging
import os
from contextlib import asynccontextmanager

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from fastapi import FastAPI
from fastapi.responses import JSONResponse

from python.config import settings
from python.database import Lead, init_db, save_lead
from python.pipeline.notifier import notify_telegram
from python.pipeline.sheets import append_lead
from python.sources.poller import poll_leads
from python.sources.webhook import router as webhook_router

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)


async def process_lead(lead: Lead):
    saved = save_lead(lead)
    if not saved:
        log.info("Duplicate skipped: %s %s", lead.name, lead.phone)
        return
    log.info("New lead: %s (%s) from %s", lead.name, lead.phone, lead.source)
    await asyncio.gather(
        notify_telegram(lead),
        asyncio.to_thread(append_lead, lead),
    )


async def poll_job():
    leads = await poll_leads()
    for lead in leads:
        await process_lead(lead)


@asynccontextmanager
async def lifespan(app: FastAPI):
    os.makedirs("data", exist_ok=True)
    init_db()

    scheduler = AsyncIOScheduler()
    scheduler.add_job(poll_job, "interval", seconds=settings.POLL_INTERVAL)
    scheduler.start()

    yield
    scheduler.shutdown()


app = FastAPI(title="Lead Automation Pipeline", lifespan=lifespan)
app.include_router(webhook_router)


@app.post("/ingest")
async def ingest(lead: Lead):
    """Internal endpoint: push a lead directly into the pipeline."""
    await process_lead(lead)
    return JSONResponse({"status": "ok"})


@app.get("/health")
async def health():
    return {"status": "ok"}
