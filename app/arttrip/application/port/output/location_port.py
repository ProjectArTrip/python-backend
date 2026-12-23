from abc import ABC, abstractmethod

from arttrip.application.domain.location.region import Region


class LocationPort(ABC):
    @abstractmethod
    def list_regions(self) -> list[Region]:
        pass
