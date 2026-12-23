from fastapi import Request

from arttrip.application.domain.exhibit_hall.exhibit_hall_services import (
    SearchExhibitHallsService,
)
from arttrip.application.port.input.exhibit_hall.use_cases import (
    SearchExhibitHallsUseCase,
)
from arttrip.bootstrap.wiring.common import Overrides, new_unit_of_work
from arttrip.inbound.http.dependencies.exhibit_hall import (
    provide_search_exhibit_halls_use_case,
)


def build_search_exhibit_halls_use_case(request: Request) -> SearchExhibitHallsUseCase:
    return SearchExhibitHallsService(
        uow=new_unit_of_work(request),
        storage=request.app.state.image_storage,
    )


def wire_exhibit_hall(overrides: Overrides) -> None:
    overrides[provide_search_exhibit_halls_use_case] = (
        build_search_exhibit_halls_use_case
    )
