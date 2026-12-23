from abc import ABC, abstractmethod
from collections.abc import Collection
from datetime import date

from arttrip.application.domain.exhibit_hall.exhibit_hall import ExhibitHall


class ExhibitHallPort(ABC):
    @abstractmethod
    def find_hall_by_name(self, name: str) -> ExhibitHall | None:
        pass

    @abstractmethod
    def find_halls_by_names(self, names: Collection[str]) -> list[ExhibitHall]:
        pass

    @abstractmethod
    def list_halls_with_ongoing(
        self, *, today: date, limit: int
    ) -> list[tuple[ExhibitHall, int]]:
        pass

    @abstractmethod
    def list_halls(
        self,
        *,
        today: date,
        keyword: str | None,
        region: str | None,
        offset: int,
        limit: int,
    ) -> list[tuple[ExhibitHall, int]]:
        pass

    @abstractmethod
    def count_halls(self, *, keyword: str | None, region: str | None) -> int:
        pass
