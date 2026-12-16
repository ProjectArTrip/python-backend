from abc import ABC, abstractmethod

from arttrip.application.port.input.banner.commands import (
    ChangeBannerActiveCommand,
    CreateBannerCommand,
    ReorderBannersCommand,
    UpdateBannerCommand,
)
from arttrip.application.port.input.banner.results import HomeBanner, ManagedBanner
from arttrip.application.port.input.pagination import OffsetPage, PageRequest


class CreateBannerUseCase(ABC):
    @abstractmethod
    def create_banner(self, command: CreateBannerCommand) -> int:
        pass


class ListBannersUseCase(ABC):
    @abstractmethod
    def list_banners(self, page: PageRequest) -> OffsetPage[ManagedBanner]:
        pass


class UpdateBannerUseCase(ABC):
    @abstractmethod
    def update_banner(self, command: UpdateBannerCommand) -> None:
        pass


class DeleteBannerUseCase(ABC):
    @abstractmethod
    def delete_banner(self, banner_id: int) -> None:
        pass


class ChangeBannerActiveUseCase(ABC):
    @abstractmethod
    def change_banner_active(self, command: ChangeBannerActiveCommand) -> None:
        pass


class ReorderBannersUseCase(ABC):
    @abstractmethod
    def reorder_banners(self, command: ReorderBannersCommand) -> None:
        pass


class ListHomeBannersUseCase(ABC):
    @abstractmethod
    def list_home_banners(self) -> tuple[HomeBanner, ...]:
        pass
