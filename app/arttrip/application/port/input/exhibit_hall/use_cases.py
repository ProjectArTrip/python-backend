from abc import ABC, abstractmethod

from arttrip.application.port.input.exhibit_hall.queries import SearchExhibitHallsQuery
from arttrip.application.port.input.exhibit_hall.results import ExhibitHallSearchItem
from arttrip.application.port.input.pagination import OffsetPage


class SearchExhibitHallsUseCase(ABC):
    @abstractmethod
    def search_exhibit_halls(
        self, query: SearchExhibitHallsQuery
    ) -> OffsetPage[ExhibitHallSearchItem]:
        pass
