from typing import Self

from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class OpenDataSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_prefix="OPENDATA_", extra="ignore"
    )

    service_key: SecretStr
    base_url: str = "https://apis.data.go.kr/B553457/cultureinfo"
    page_size: int = Field(default=20, ge=1, le=30)
    timeout_seconds: float = Field(default=10, gt=0)
    min_request_interval_seconds: float = Field(default=0.2, ge=0, le=5)
    max_throttle_wait_seconds: float = Field(default=2, gt=0)
    excluded_areas: list[str] = Field(default_factory=lambda: ["인천"])

    @model_validator(mode="after")
    def _throttle_wait_exceeds_interval(self) -> Self:
        if self.max_throttle_wait_seconds <= self.min_request_interval_seconds:
            raise ValueError(
                "OPENDATA_MAX_THROTTLE_WAIT_SECONDS must exceed "
                "OPENDATA_MIN_REQUEST_INTERVAL_SECONDS"
            )
        return self
