from __future__ import annotations

import xml.etree.ElementTree as ET
from datetime import datetime

from app.schemas.announcement import AnnouncementIngest


class AnnouncementParser:
    """Parse XML documents into Announcement objects."""

    def parse(self, xml_content: str) -> list[AnnouncementIngest]:
        """Parse the XML content and return announcement payloads."""

        root = ET.fromstring(xml_content)
        announcements: list[AnnouncementIngest] = []
        for element in root.findall(".//item"):
            tse_id = element.findtext("id", default="").strip()
            subject = element.findtext("title", default="").strip()
            body = element.findtext("description", default="").strip()
            raw_date = element.findtext("pubDate", default="").strip()
            published_at = self._parse_datetime(raw_date)
            announcements.append(
                AnnouncementIngest(tse_id=tse_id, subject=subject, body=body, published_at=published_at)
            )
        return announcements

    def _parse_datetime(self, value: str) -> datetime:
        """Attempt to parse the RSS datetime string."""

        try:
            return datetime.strptime(value, "%a, %d %b %Y %H:%M:%S %z")
        except ValueError:
            return datetime.utcnow()
