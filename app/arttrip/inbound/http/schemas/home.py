from pydantic import Field

from arttrip.application.domain.banner.banner_action import BannerAction
from arttrip.inbound.http.schemas.base import ApiModel, QueryParams
from arttrip.inbound.http.schemas.exhibits import ExhibitSummaryResponse


class HomeExhibitListResponse(ApiModel):
    exhibits: list[ExhibitSummaryResponse]


class HomeGenreParams(QueryParams):
    genre_id: int = Field(gt=0)


class HomeExhibitHallResponse(ApiModel):
    exhibit_hall_id: int
    name: str
    region: str
    sido: str | None
    city: str | None
    ongoing_exhibit_count: int
    image_url: str | None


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


class HomeArtistResponse(ApiModel):
    artist_id: int
    name: str
    genres: list[str]
    profile_image_url: str | None


class HomeArtistListResponse(ApiModel):
    artists: list[HomeArtistResponse]
