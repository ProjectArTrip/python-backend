from arttrip.application.port.input.location.results import SidoView
from arttrip.application.port.input.location.use_cases import ListSidosUseCase
from arttrip.application.port.output.unit_of_work import UnitOfWork


class ListSidosService(ListSidosUseCase):
    def __init__(self, *, uow: UnitOfWork) -> None:
        self._uow = uow

    def list_sidos(self) -> list[SidoView]:
        with self._uow as uow:
            return [
                SidoView(name=sido.name, image_url=sido.image_url)
                for sido in uow.locations.list_sidos()
            ]
