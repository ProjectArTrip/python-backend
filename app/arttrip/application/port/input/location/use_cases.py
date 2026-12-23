from abc import ABC, abstractmethod

from arttrip.application.port.input.location.results import RegionView


class ListDomesticRegionsUseCase(ABC):
    @abstractmethod
    def list_domestic_regions(self) -> list[RegionView]:
        pass
