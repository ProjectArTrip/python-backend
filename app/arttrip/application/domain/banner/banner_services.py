from datetime import UTC, datetime

from arttrip.application.domain.banner.banner import Banner
from arttrip.application.port.input.banner.results import HomeBanner
from arttrip.application.port.input.banner.use_cases import ListHomeBannersUseCase
from arttrip.application.port.output.image_storage_port import ImageStoragePort
from arttrip.application.port.output.unit_of_work import UnitOfWork


class ListHomeBannersService(ListHomeBannersUseCase):
    def __init__(self, *, uow: UnitOfWork, storage: ImageStoragePort) -> None:
        self._uow = uow
        self._storage = storage

    def list_home_banners(self) -> tuple[HomeBanner, ...]:
        now = datetime.now(UTC)
        with self._uow as uow:
            return tuple(
                to_home_banner(banner, self._storage)
                for banner in uow.banners.list_visible(now)
                if banner.is_visible_at(now)
            )


def to_home_banner(banner: Banner, storage: ImageStoragePort) -> HomeBanner:
    banner_id = banner.id
    if banner_id is None:
        raise RuntimeError("banner loaded from storage must have an id")
    return HomeBanner(
        banner_id=banner_id,
        title=banner.title,
        subtitle=banner.subtitle,
        button_label=banner.button_label,
        action=banner.action,
        image_url=(
            storage.public_url(banner.image_key)
            if banner.image_key is not None
            else None
        ),
        exhibit_id=banner.exhibit_id,
    )
