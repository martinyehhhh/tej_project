from app.classification.categories import AnnouncementCategory
from app.classification.classifier import classify
from app.schemas.announcement import AnnouncementBase


def test_classify_material_information():
    announcement = AnnouncementBase(tse_id="123", subject="重大訊息：重要公告", body="")
    assert classify(announcement) == AnnouncementCategory.MATERIAL_INFORMATION


def test_classify_other_when_no_match():
    announcement = AnnouncementBase(tse_id="123", subject="一般公告", body="")
    assert classify(announcement) == AnnouncementCategory.OTHER
