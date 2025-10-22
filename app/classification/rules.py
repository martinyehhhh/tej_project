from collections.abc import Iterable
from dataclasses import dataclass

from app.classification.categories import AnnouncementCategory


@dataclass(frozen=True)
class Rule:
    """Represents a keyword based classification rule."""

    keywords: tuple[str, ...]
    category: AnnouncementCategory


DEFAULT_RULES: tuple[Rule, ...] = (
    Rule(keywords=("material information", "重大訊息"), category=AnnouncementCategory.MATERIAL_INFORMATION),
    Rule(keywords=("financial", "財務"), category=AnnouncementCategory.FINANCIAL),
    Rule(keywords=("shareholder", "股東會"), category=AnnouncementCategory.SHAREHOLDER_MEETING),
    Rule(keywords=("suspension", "暫停"), category=AnnouncementCategory.SUSPENSION),
)


def detect_category(subject: str, rules: Iterable[Rule] = DEFAULT_RULES) -> AnnouncementCategory:
    """Detect the first matching category based on keywords found in the subject."""

    lowered_subject = subject.lower()
    for rule in rules:
        if any(keyword in lowered_subject for keyword in (k.lower() for k in rule.keywords)):
            return rule.category
    return AnnouncementCategory.OTHER
