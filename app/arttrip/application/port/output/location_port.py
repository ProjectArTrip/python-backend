from abc import ABC, abstractmethod

from arttrip.application.domain.location.sido import Sido


class LocationPort(ABC):
    @abstractmethod
    def list_sidos(self) -> list[Sido]:
        pass
