from collections.abc import Sequence

from app.classification import classifier
from app.core.repositories import AnnouncementRepository
from app.ingestion.fetcher import AnnouncementFetcher
from app.ingestion.parser import AnnouncementParser
from app.schemas.announcement import AnnouncementCreate, AnnouncementIngest, AnnouncementRead


class IngestionPipeline:
    """Coordinate fetching, parsing, classification, and persistence."""

    def __init__(
        self,
        fetcher: AnnouncementFetcher,
        parser: AnnouncementParser,
        repository: AnnouncementRepository,
    ) -> None:
        self._fetcher = fetcher
        self._parser = parser
        self._repository = repository

    async def run(self) -> Sequence[AnnouncementRead]:
        """Execute the pipeline and persist announcements."""

        xml_content = await self._fetcher.fetch()
        parsed_announcements = self._parser.parse(xml_content)
        created_entries: list[AnnouncementRead] = []
        for parsed in parsed_announcements:
            announcement = self._prepare(parsed)
            created = await self._repository.create_if_not_exists(announcement)
            if created:
                created_entries.append(created)
        return created_entries

    def _prepare(self, parsed: AnnouncementIngest) -> AnnouncementCreate:
        category = classifier.classify(parsed)
        return AnnouncementCreate(
            tse_id=parsed.tse_id,
            subject=parsed.subject,
            body=parsed.body,
            category=category,
            formatted_body=None,
        )
