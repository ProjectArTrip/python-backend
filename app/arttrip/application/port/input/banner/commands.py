from dataclasses import dataclass
from datetime import datetime

from arttrip.application.domain.image.stored_images import UploadedImage


@dataclass(frozen=True)
class CreateBannerCommand:
    admin_id: int
    title: str
    image: UploadedImage
    exhibit_id: int
    display_order: int
    active: bool
    visible_from: datetime
    visible_to: datetime


@dataclass(frozen=True)
class UpdateBannerCommand:
    banner_id: int
    title: str
    image: UploadedImage
    exhibit_id: int
    display_order: int
    active: bool
    visible_from: datetime
    visible_to: datetime


@dataclass(frozen=True)
class ChangeBannerActiveCommand:
    banner_id: int
    active: bool


@dataclass(frozen=True)
class ReorderBannersCommand:
    banner_ids: tuple[int, ...]
