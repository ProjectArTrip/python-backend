from abc import ABC, abstractmethod

from arttrip.application.port.input.location.results import SidoView


class ListSidosUseCase(ABC):
    @abstractmethod
    def list_sidos(self) -> list[SidoView]:
        pass
