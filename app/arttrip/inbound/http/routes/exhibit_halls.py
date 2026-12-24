from typing import Annotated

from fastapi import APIRouter, Query

from arttrip.application.domain.image.exceptions import ImageError
from arttrip.application.port.input.exhibit_hall.queries import SearchExhibitHallsQuery
from arttrip.application.port.input.pagination import PageRequest
from arttrip.inbound.http.dependencies.exhibit_hall import SearchExhibitHallsUseCaseDep
from arttrip.inbound.http.openapi import error_responses
from arttrip.inbound.http.schemas.base import PageResponse
from arttrip.inbound.http.schemas.exhibit_halls import (
    ExhibitHallListItemResponse,
    ExhibitHallListParams,
)

router = APIRouter()


@router.get(
    "",
    response_model=PageResponse[ExhibitHallListItemResponse],
    responses=error_responses(ImageError.storage_unavailable),
)
def list_exhibit_halls(
    use_case: SearchExhibitHallsUseCaseDep,
    params: Annotated[ExhibitHallListParams, Query()],
) -> PageResponse[ExhibitHallListItemResponse]:
    keyword = params.keyword.strip() if params.keyword is not None else ""
    result = use_case.search_exhibit_halls(
        SearchExhibitHallsQuery(
            keyword=keyword or None,
            region=params.region,
            paging=PageRequest(page=params.page, size=params.size),
        )
    )
    return PageResponse[ExhibitHallListItemResponse].of(
        result,
        items=[
            ExhibitHallListItemResponse(
                exhibit_hall_id=item.exhibit_hall_id,
                name=item.name,
                region=item.region,
                sido=item.sido,
                city=item.city,
                hall_type=item.hall_type,
                image_url=item.image_url,
            )
            for item in result.items
        ],
    )
