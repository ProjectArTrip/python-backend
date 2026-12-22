from abc import ABC, abstractmethod

from arttrip.application.port.input.artist.results import ArtistSummary
from arttrip.application.port.input.exhibit.results import ExhibitSummary
from arttrip.application.port.input.exhibit_hall.results import ExhibitHallSearchItem
from arttrip.application.port.input.home.queries import (
    ListGenreExhibitsQuery,
    ListTodayExhibitsQuery,
)


class ListTodayExhibitsUseCase(ABC):
    @abstractmethod
    def list_today_exhibits(
        self, query: ListTodayExhibitsQuery
    ) -> tuple[ExhibitSummary, ...]:
        pass


class ListGenreExhibitsUseCase(ABC):
    @abstractmethod
    def list_genre_exhibits(
        self, query: ListGenreExhibitsQuery
    ) -> tuple[ExhibitSummary, ...]:
        pass


class ListHomeExhibitHallsUseCase(ABC):
    @abstractmethod
    def list_home_exhibit_halls(self) -> tuple[ExhibitHallSearchItem, ...]:
        pass


class ListHomeArtistsUseCase(ABC):
    @abstractmethod
    def list_home_artists(self) -> tuple[ArtistSummary, ...]:
        pass
