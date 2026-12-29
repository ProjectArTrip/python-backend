from datetime import date
from typing import Final

from pydantic import Field

from arttrip.application.domain.exhibit.exhibit_list_sort import ExhibitListSort
from arttrip.application.domain.exhibit.exhibit_status import ExhibitStatus
from arttrip.inbound.http.pagination import DEFAULT_PAGE_SIZE, PageSize
from arttrip.inbound.http.query_params import AreaName, SearchText
from arttrip.inbound.http.schemas.base import ApiModel, QueryParams

MAX_FILTER_VALUE: Final = 20
CURSOR_MAX_LENGTH: Final = 200


class ExhibitHallResponse(ApiModel):
    name: str
    address: str | None
    phone: str | None
    homepage_url: str | None
    opening_hours: str | None
    closed_days: str | None
    sido: str | None
    sigugun: str | None
    latitude: float
    longitude: float


class ExhibitHallSummaryResponse(ApiModel):
    name: str
    sido: str | None
    sigugun: str | None


class ExhibitDetailResponse(ApiModel):
    exhibit_id: int
    title: str | None
    description: str | None
    poster_url: str | None
    ticket_url: str | None
    status: ExhibitStatus
    start_date: date | None
    end_date: date | None
    hall: ExhibitHallResponse
    is_favorite: bool
    review_count: int


class ExhibitSummaryResponse(ApiModel):
    exhibit_id: int
    title: str | None
    poster_url: str | None
    status: ExhibitStatus
    start_date: date | None
    end_date: date | None
    hall: ExhibitHallSummaryResponse
    is_favorite: bool


class ExhibitListResponse(ApiModel):
    exhibits: list[ExhibitSummaryResponse]
    total_count: int
    next_cursor: str | None
    has_next: bool


class RecentExhibitListResponse(ApiModel):
    exhibits: list[ExhibitSummaryResponse]


class SidoResponse(ApiModel):
    sido: str
    image_url: str | None


class SidoListResponse(ApiModel):
    sidos: list[SidoResponse]


class ExhibitListParams(QueryParams):
    cursor: str | None = Field(default=None, max_length=CURSOR_MAX_LENGTH)
    sort: ExhibitListSort = ExhibitListSort.POPULAR
    size: PageSize = DEFAULT_PAGE_SIZE
    keyword: SearchText = None
    start_date: date | None = None
    end_date: date | None = None
    sido: AreaName = None
    sigugun: AreaName = None
    genre_ids: list[int] | None = Field(default=None, max_length=MAX_FILTER_VALUE)
    style_ids: list[int] | None = Field(default=None, max_length=MAX_FILTER_VALUE)
