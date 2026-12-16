from datetime import datetime
from typing import Annotated, Final

from fastapi import UploadFile
from pydantic import Field

from arttrip.application.domain.banner.banner_status import BannerStatus
from arttrip.application.domain.banner.banner_type import BannerType
from arttrip.inbound.http.schemas.base import ApiModel

BANNER_TITLE_MAX_LENGTH: Final = 100


class BannerCreateRequest(ApiModel):
    title: str = Field(min_length=1, max_length=BANNER_TITLE_MAX_LENGTH)
    image: UploadFile
    exhibit_id: int = Field(gt=0)
    display_order: int = Field(ge=0)
    active: bool
    visible_from: datetime
    visible_to: datetime


class AdminBannerCreatedResponse(ApiModel):
    banner_id: int


class AdminBannerListItemResponse(ApiModel):
    banner_id: int
    title: str
    image_url: str | None
    exhibit_id: int | None
    display_order: int
    active: bool
    banner_type: BannerType
    visible_from: datetime | None
    visible_to: datetime | None
    status: BannerStatus


class ChangeBannerActiveRequest(ApiModel):
    active: bool


class ReorderBannersRequest(ApiModel):
    banner_ids: list[Annotated[int, Field(gt=0)]] = Field(min_length=1)
