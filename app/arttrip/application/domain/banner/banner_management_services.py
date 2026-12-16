from datetime import UTC, datetime
from typing import Final

from arttrip.application.domain.banner.banner import Banner
from arttrip.application.domain.banner.banner_order import arrange_banners
from arttrip.application.domain.banner.exceptions import BannerError
from arttrip.application.domain.exhibit.exceptions import ExhibitError
from arttrip.application.domain.image.stored_images import (
    delete_all_quietly,
    upload_all,
)
from arttrip.application.port.input.banner.commands import (
    ChangeBannerActiveCommand,
    CreateBannerCommand,
    ReorderBannersCommand,
    UpdateBannerCommand,
)
from arttrip.application.port.input.banner.results import ManagedBanner
from arttrip.application.port.input.banner.use_cases import (
    ChangeBannerActiveUseCase,
    CreateBannerUseCase,
    DeleteBannerUseCase,
    ListBannersUseCase,
    ReorderBannersUseCase,
    UpdateBannerUseCase,
)
from arttrip.application.port.input.pagination import OffsetPage, PageRequest
from arttrip.application.port.output.image_storage_port import ImageStoragePort
from arttrip.application.port.output.unit_of_work import UnitOfWork

BANNER_IMAGE_FOLDER: Final = "banners"


class CreateBannerService(CreateBannerUseCase):
    def __init__(self, *, uow: UnitOfWork, storage: ImageStoragePort) -> None:
        self._uow = uow
        self._storage = storage

    def create_banner(self, command: CreateBannerCommand) -> int:
        keys = upload_all(self._storage, [command.image], folder=BANNER_IMAGE_FOLDER)
        try:
            banner = Banner.create(
                title=command.title,
                image_key=keys[0],
                exhibit_id=command.exhibit_id,
                display_order=command.display_order,
                active=command.active,
                visible_from=command.visible_from,
                visible_to=command.visible_to,
                created_by=command.admin_id,
            )
            with self._uow as uow:
                if uow.exhibits.find_by_id(command.exhibit_id) is None:
                    raise ExhibitError.not_found()
                uow.banners.add(banner)
                banner_id = banner.id
        except Exception:
            delete_all_quietly(self._storage, keys)
            raise
        if banner_id is None:
            raise RuntimeError("banner must be persisted before returning its id")
        return banner_id


class ListBannersService(ListBannersUseCase):
    def __init__(self, *, uow: UnitOfWork, storage: ImageStoragePort) -> None:
        self._uow = uow
        self._storage = storage

    def list_banners(self, page: PageRequest) -> OffsetPage[ManagedBanner]:
        now = datetime.now(UTC)
        with self._uow as uow:
            total = uow.banners.count()
            banners = uow.banners.list_page(offset=page.offset, limit=page.size)
            return OffsetPage(
                items=tuple(
                    to_managed_banner(banner, self._storage, now) for banner in banners
                ),
                page=page.page,
                size=page.size,
                total_elements=total,
            )


class UpdateBannerService(UpdateBannerUseCase):
    def __init__(self, *, uow: UnitOfWork, storage: ImageStoragePort) -> None:
        self._uow = uow
        self._storage = storage

    def update_banner(self, command: UpdateBannerCommand) -> None:
        new_keys = upload_all(
            self._storage, [command.image], folder=BANNER_IMAGE_FOLDER
        )
        try:
            with self._uow as uow:
                banner = uow.banners.find_by_id(command.banner_id)
                if banner is None:
                    raise BannerError.not_found()
                if uow.exhibits.find_by_id(command.exhibit_id) is None:
                    raise ExhibitError.not_found()
                banner.revise(
                    title=command.title,
                    exhibit_id=command.exhibit_id,
                    display_order=command.display_order,
                    active=command.active,
                    visible_from=command.visible_from,
                    visible_to=command.visible_to,
                )
                previous_key = banner.replace_image(new_keys[0])
        except Exception:
            # 실패하면 방금 올린 새 이미지만 지운다. 기존 이미지는 아직 쓰이고 있다
            delete_all_quietly(self._storage, new_keys)
            raise
        if previous_key is not None:
            delete_all_quietly(self._storage, [previous_key])


class DeleteBannerService(DeleteBannerUseCase):
    def __init__(self, *, uow: UnitOfWork, storage: ImageStoragePort) -> None:
        self._uow = uow
        self._storage = storage

    def delete_banner(self, banner_id: int) -> None:
        with self._uow as uow:
            banner = uow.banners.find_by_id(banner_id)
            if banner is None:
                raise BannerError.not_found()
            if banner.is_fixed:
                raise BannerError.fixed_not_editable()
            image_key = banner.image_key
            uow.banners.remove(banner)
        if image_key is not None:
            delete_all_quietly(self._storage, [image_key])


class ChangeBannerActiveService(ChangeBannerActiveUseCase):
    def __init__(self, *, uow: UnitOfWork) -> None:
        self._uow = uow

    def change_banner_active(self, command: ChangeBannerActiveCommand) -> None:
        with self._uow as uow:
            banner = uow.banners.find_by_id(command.banner_id)
            if banner is None:
                raise BannerError.not_found()
            banner.change_active(active=command.active)


class ReorderBannersService(ReorderBannersUseCase):
    def __init__(self, *, uow: UnitOfWork) -> None:
        self._uow = uow

    def reorder_banners(self, command: ReorderBannersCommand) -> None:
        with self._uow as uow:
            arrange_banners(uow.banners.list_all(), command.banner_ids)


def to_managed_banner(
    banner: Banner, storage: ImageStoragePort, now: datetime
) -> ManagedBanner:
    banner_id = banner.id
    if banner_id is None:
        raise RuntimeError("banner loaded from storage must have an id")
    return ManagedBanner(
        banner_id=banner_id,
        banner_type=banner.banner_type,
        title=banner.title,
        image_url=(
            storage.public_url(banner.image_key)
            if banner.image_key is not None
            else None
        ),
        exhibit_id=banner.exhibit_id,
        display_order=banner.display_order,
        active=banner.active,
        visible_from=banner.visible_from,
        visible_to=banner.visible_to,
        status=banner.status_at(now),
    )
