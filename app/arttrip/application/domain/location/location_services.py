from arttrip.application.port.input.location.results import RegionView
from arttrip.application.port.input.location.use_cases import (
    ListDomesticRegionsUseCase,
)
from arttrip.application.port.output.unit_of_work import UnitOfWork


class ListDomesticRegionsService(ListDomesticRegionsUseCase):
    def __init__(self, *, uow: UnitOfWork) -> None:
        self._uow = uow

    def list_domestic_regions(self) -> list[RegionView]:
        with self._uow as uow:
            return [
                RegionView(name=region.name, image_url=region.image_url)
                for region in uow.locations.list_regions()
            ]
