from typing import List

from fastapi import APIRouter, Depends

from app.core.repositories import AnnouncementRepository, get_announcement_repository
from app.schemas.announcement import AnnouncementCreate, AnnouncementRead

router = APIRouter()


@router.get("/", response_model=List[AnnouncementRead])
async def list_announcements(
    repository: AnnouncementRepository = Depends(get_announcement_repository),
) -> List[AnnouncementRead]:
    """Return the most recent announcements."""

    return await repository.list_recent()


@router.post("/", response_model=AnnouncementRead, status_code=201)
async def create_announcement(
    payload: AnnouncementCreate,
    repository: AnnouncementRepository = Depends(get_announcement_repository),
) -> AnnouncementRead:
    """Create a new announcement entry."""

    return await repository.create(payload)
