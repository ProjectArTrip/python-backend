from pydantic import Field

from arttrip.application.domain.banner.banner_action import BannerAction
from arttrip.application.domain.exhibit_hall.exhibit_hall_type import ExhibitHallType
from arttrip.inbound.http.schemas.base import ApiModel
from arttrip.inbound.http.schemas.exhibits import ExhibitSummaryResponse


class HomeExhibitListResponse(ApiModel):
    exhibits: list[ExhibitSummaryResponse]


class HomeGenreParams(ApiModel):
    genre_id: int = Field(gt=0)


class HomeExhibitHallResponse(ApiModel):
    exhibit_hall_id: int
    name: str
    region: str
    latitude: float
    longitude: float
    ongoing_exhibit_count: int
    image_url: str | None
    hall_type: ExhibitHallType | None


class HomeExhibitHallListResponse(ApiModel):
    exhibit_halls: list[HomeExhibitHallResponse]


class HomeBannerResponse(ApiModel):
    banner_id: int
    title: str
    subtitle: str | None
    button_label: str | None
    action: BannerAction
    image_url: str | None
    exhibit_id: int | None


class HomeBannerListResponse(ApiModel):
    banners: list[HomeBannerResponse]
