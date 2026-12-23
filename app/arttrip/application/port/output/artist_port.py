from abc import ABC, abstractmethod

from arttrip.application.domain.artist.artist import Artist


class ArtistPort(ABC):
    @abstractmethod
    def list_recent(self, *, limit: int) -> list[Artist]:
        pass

    @abstractmethod
    def add(self, artist: Artist) -> None:
        pass
