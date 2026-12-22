from dataclasses import dataclass
from datetime import datetime

from arttrip.application.domain.banner.banner_action import BannerAction
from arttrip.application.domain.banner.banner_status import BannerStatus
from arttrip.application.domain.banner.banner_type import BannerType


@dataclass(frozen=True)
class ManagedBanner:
    banner_id: int
    banner_type: BannerType
    title: str
    image_url: str | None
    exhibit_id: int | None
    display_order: int
    active: bool
    visible_from: datetime | None
    visible_to: datetime | None
    status: BannerStatus


@dataclass(frozen=True)
class HomeBanner:
    banner_id: int
    title: str
    subtitle: str | None
    button_label: str | None
    action: BannerAction
    image_url: str | None
    exhibit_id: int | None
