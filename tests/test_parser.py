from app.ingestion.parser import AnnouncementParser


XML_SAMPLE = """
<rss>
    <channel>
        <item>
            <id>123</id>
            <title>重大訊息</title>
            <description>內容</description>
            <pubDate>Mon, 01 Jan 2024 08:00:00 +0800</pubDate>
        </item>
    </channel>
</rss>
"""


def test_parser_returns_announcements():
    parser = AnnouncementParser()
    announcements = parser.parse(XML_SAMPLE)
    assert len(announcements) == 1
    assert announcements[0].tse_id == "123"
    assert announcements[0].subject == "重大訊息"
