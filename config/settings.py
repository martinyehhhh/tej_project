from functools import lru_cache
from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application configuration loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=False)

    app_name: str = "tej-announcement-service"
    environment: str = "development"

    tse_announcements_url: str = "https://www.twse.com.tw/rwd/en/announcement"
    mysql_dsn: str = "mysql+asyncmy://user:password@localhost:3306/tej"

    fetch_cron: str = "*/5 * * * *"
    enable_scheduler: bool = True

    log_level: str = "INFO"
    sentry_dsn: Optional[str] = None


@lru_cache

def get_settings() -> Settings:
    """Return a cached settings instance."""

    return Settings()


settings = get_settings()
