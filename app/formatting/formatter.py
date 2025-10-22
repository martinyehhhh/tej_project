from __future__ import annotations

from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from app.classification.categories import AnnouncementCategory
from app.schemas.announcement import AnnouncementRead

_TEMPLATE_DIR = Path(__file__).parent / "templates"
_ENV = Environment(loader=FileSystemLoader(_TEMPLATE_DIR), autoescape=select_autoescape())


class Formatter:
    """Render announcements into formatted text based on category."""

    def render(self, announcement: AnnouncementRead) -> str | None:
        if announcement.category != AnnouncementCategory.MATERIAL_INFORMATION:
            return None
        template = _ENV.get_template("material_information.j2")
        return template.render(
            subject=announcement.subject,
            body=announcement.body,
            company_name="",
        )
