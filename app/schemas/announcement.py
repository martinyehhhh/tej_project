from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.classification.categories import AnnouncementCategory


class AnnouncementBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    tse_id: str
    subject: str
    body: str


class AnnouncementIngest(AnnouncementBase):
    published_at: datetime


class AnnouncementCreate(AnnouncementBase):
    category: AnnouncementCategory | None = None
    formatted_body: str | None = None


class AnnouncementRead(AnnouncementCreate):
    id: int
    created_at: datetime
    updated_at: datetime
