from enum import Enum


class AnnouncementCategory(str, Enum):
    """Categories used to classify announcements."""

    MATERIAL_INFORMATION = "material_information"
    FINANCIAL = "financial"
    SHAREHOLDER_MEETING = "shareholder_meeting"
    SUSPENSION = "suspension"
    OTHER = "other"
