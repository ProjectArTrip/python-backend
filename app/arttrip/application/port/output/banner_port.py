from abc import ABC, abstractmethod

from arttrip.application.domain.banner.banner import Banner


class BannerPort(ABC):
    @abstractmethod
    def add(self, banner: Banner) -> None:
        pass

    @abstractmethod
    def list_page(self, *, offset: int, limit: int) -> list[Banner]:
        pass

    @abstractmethod
    def count(self) -> int:
        pass

    @abstractmethod
    def find_by_id(self, banner_id: int) -> Banner | None:
        pass

    @abstractmethod
    def remove(self, banner: Banner) -> None:
        pass

    @abstractmethod
    def list_all(self) -> list[Banner]:
        pass
