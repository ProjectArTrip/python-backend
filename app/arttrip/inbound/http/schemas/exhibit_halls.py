from arttrip.application.domain.exhibit_hall.exhibit_hall_type import ExhibitHallType
from arttrip.inbound.http.query_params import Region, SearchText
from arttrip.inbound.http.schemas.base import ApiModel, PageParams


class ExhibitHallListParams(PageParams):
    keyword: SearchText = None
    region: Region = None


class ExhibitHallListItemResponse(ApiModel):
    exhibit_hall_id: int
    name: str
    region: str
    sido: str | None
    city: str | None
    hall_type: ExhibitHallType | None
    image_url: str | None
