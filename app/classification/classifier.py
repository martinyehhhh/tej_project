from app.classification.categories import AnnouncementCategory
from app.classification.rules import DEFAULT_RULES, detect_category
from app.schemas.announcement import AnnouncementBase


def classify(announcement: AnnouncementBase) -> AnnouncementCategory:
    """Classify the announcement using keyword rules."""

    return detect_category(announcement.subject, DEFAULT_RULES)
