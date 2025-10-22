from typing import Any

import httpx

from config.settings import settings


class AnnouncementFetcher:
    """Fetch announcements XML feeds from the TSE endpoint."""

    def __init__(self, client: httpx.AsyncClient | None = None) -> None:
        self._client = client or httpx.AsyncClient(timeout=httpx.Timeout(30.0))

    async def fetch(self, params: dict[str, Any] | None = None) -> str:
        """Return the raw XML content for the given parameters."""

        response = await self._client.get(settings.tse_announcements_url, params=params)
        response.raise_for_status()
        return response.text

    async def aclose(self) -> None:
        """Close the underlying HTTP client."""

        await self._client.aclose()
