from fastapi import Request

from arttrip.application.domain.location.location_services import ListSidosService
from arttrip.application.port.input.location.use_cases import ListSidosUseCase
from arttrip.bootstrap.wiring.common import Overrides, new_unit_of_work
from arttrip.inbound.http.dependencies.location import provide_list_sidos_use_case


def build_list_sidos_use_case(request: Request) -> ListSidosUseCase:
    return ListSidosService(uow=new_unit_of_work(request))


def wire_location(overrides: Overrides) -> None:
    overrides[provide_list_sidos_use_case] = build_list_sidos_use_case
