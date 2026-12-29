from arttrip.application.domain.exhibit_hall.exhibit_hall_type import ExhibitHallType
from arttrip.inbound.http.query_params import AreaName, SearchText
from arttrip.inbound.http.schemas.base import ApiModel, PageParams


class ExhibitHallListParams(PageParams):
    keyword: SearchText = None
    sido: AreaName = None


class ExhibitHallListItemResponse(ApiModel):
    exhibit_hall_id: int
    name: str
    sido: str | None
    sigugun: str | None
    hall_type: ExhibitHallType | None
    image_url: str | None
