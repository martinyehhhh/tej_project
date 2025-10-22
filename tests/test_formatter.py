from app.classification.categories import AnnouncementCategory
from app.formatting.formatter import Formatter
from app.schemas.announcement import AnnouncementRead
from datetime import datetime


def test_formatter_renders_material_information():
    formatter = Formatter()
    announcement = AnnouncementRead(
        id=1,
        tse_id="123",
        subject="重大訊息",
        body="公告內容",
        category=AnnouncementCategory.MATERIAL_INFORMATION,
        formatted_body=None,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
    output = formatter.render(announcement)
    assert output is not None
    assert "重大訊息" in output


def test_formatter_returns_none_for_other_category():
    formatter = Formatter()
    announcement = AnnouncementRead(
        id=1,
        tse_id="123",
        subject="一般公告",
        body="公告內容",
        category=AnnouncementCategory.OTHER,
        formatted_body=None,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
    assert formatter.render(announcement) is None
