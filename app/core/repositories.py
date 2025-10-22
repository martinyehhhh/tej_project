from __future__ import annotations

from typing import Optional

from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.classification.categories import AnnouncementCategory
from app.core.database import get_session
from app.core.models import Announcement
from app.schemas.announcement import AnnouncementCreate, AnnouncementRead


class AnnouncementRepository:
    """Data access layer for announcements."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def list_recent(self, limit: int = 20) -> list[AnnouncementRead]:
        result = await self._session.execute(
            select(Announcement).order_by(Announcement.created_at.desc()).limit(limit)
        )
        records = result.scalars().all()
        return [AnnouncementRead.model_validate(row) for row in records]

    async def create(self, payload: AnnouncementCreate) -> AnnouncementRead:
        announcement = Announcement(
            tse_id=payload.tse_id,
            subject=payload.subject,
            body=payload.body,
            category=payload.category,
            formatted_body=payload.formatted_body,
        )
        self._session.add(announcement)
        await self._session.commit()
        await self._session.refresh(announcement)
        return AnnouncementRead.model_validate(announcement)

    async def create_if_not_exists(self, payload: AnnouncementCreate) -> Optional[AnnouncementRead]:
        result = await self._session.execute(select(Announcement).where(Announcement.tse_id == payload.tse_id))
        existing = result.scalar_one_or_none()
        if existing:
            return None
        created = await self.create(payload)
        return created

    async def update_category(self, tse_id: str, category: AnnouncementCategory) -> None:
        result = await self._session.execute(select(Announcement).where(Announcement.tse_id == tse_id))
        announcement = result.scalar_one_or_none()
        if not announcement:
            return
        announcement.category = category
        await self._session.commit()

    async def update_formatted_body(self, tse_id: str, formatted_body: str) -> None:
        result = await self._session.execute(select(Announcement).where(Announcement.tse_id == tse_id))
        announcement = result.scalar_one_or_none()
        if not announcement:
            return
        announcement.formatted_body = formatted_body
        await self._session.commit()


async def get_announcement_repository(session: AsyncSession = Depends(get_session)) -> AnnouncementRepository:
    return AnnouncementRepository(session)
