from abc import ABC, abstractmethod

from arttrip.application.port.input.pagination import OffsetPage
from arttrip.application.port.input.venue.queries import SearchVenuesQuery
from arttrip.application.port.input.venue.results import VenueSummary


class SearchVenuesUseCase(ABC):
    @abstractmethod
    def search_venues(self, query: SearchVenuesQuery) -> OffsetPage[VenueSummary]:
        pass
