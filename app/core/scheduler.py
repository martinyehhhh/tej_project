from __future__ import annotations

import logging

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from fastapi import FastAPI

from app.core.database import SessionLocal
from app.core.repositories import AnnouncementRepository
from app.ingestion.fetcher import AnnouncementFetcher
from app.ingestion.parser import AnnouncementParser
from app.ingestion.pipeline import IngestionPipeline

logger = logging.getLogger(__name__)


def register_scheduler(app: FastAPI) -> None:
    """Register an APScheduler job to ingest announcements."""

    scheduler = AsyncIOScheduler()

    async def ingest_job() -> None:
        async with SessionLocal() as session:
            repository = AnnouncementRepository(session)
            fetcher = AnnouncementFetcher()
            parser = AnnouncementParser()
            pipeline = IngestionPipeline(fetcher, parser, repository)
            try:
                created = await pipeline.run()
                logger.info("Ingested %d announcements", len(created))
            except Exception as exc:  # pragma: no cover - safety net
                logger.exception("Failed to ingest announcements: %s", exc)

    scheduler.add_job(ingest_job, "cron", minute="*/5", id="ingest_announcements", replace_existing=True)

    @app.on_event("startup")
    async def start_scheduler() -> None:  # pragma: no cover - integration only
        if not scheduler.running:
            scheduler.start()
            await ingest_job()

    @app.on_event("shutdown")
    async def stop_scheduler() -> None:  # pragma: no cover - integration only
        if scheduler.running:
            scheduler.shutdown(wait=False)
