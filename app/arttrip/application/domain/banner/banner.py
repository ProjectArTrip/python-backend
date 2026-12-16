from datetime import datetime

from arttrip.application.domain.banner.banner_action import BannerAction
from arttrip.application.domain.banner.banner_status import BannerStatus
from arttrip.application.domain.banner.banner_type import BannerType
from arttrip.application.domain.banner.exceptions import BannerError
from arttrip.application.util.utc import to_utc

ACTION_BY_TYPE: dict[BannerType, BannerAction] = {
    BannerType.GENERAL: BannerAction.MOVE_EXHIBIT_DETAIL,
    BannerType.ARTIST_REGISTER: BannerAction.MOVE_ARTIST_REQUEST,
    BannerType.EXHIBIT_REPORT: BannerAction.MOVE_EXHIBIT_REPORT,
}


class Banner:
    def __init__(
        self,
        *,
        id_: int | None,
        title: str,
        subtitle: str | None = None,
        image_key: str | None,
        exhibit_id: int | None,
        display_order: int,
        active: bool,
        banner_type: BannerType,
        visible_from: datetime | None,
        visible_to: datetime | None,
        created_by: int | None,
        button_label: str | None = None,
    ) -> None:
        self._id = id_
        self.title = title
        self.subtitle = subtitle
        self.image_key = image_key
        self.exhibit_id = exhibit_id
        self.display_order = display_order
        self.active = active
        self.banner_type = banner_type
        self.visible_from = visible_from
        self.visible_to = visible_to
        self.created_by = created_by
        self.button_label = button_label

    @property
    def id(self) -> int | None:
        return self._id

    @property
    def is_fixed(self) -> bool:
        return self.banner_type is not BannerType.GENERAL

    @property
    def action(self) -> BannerAction:
        return ACTION_BY_TYPE[self.banner_type]

    @classmethod
    def create(
        cls,
        *,
        title: str,
        image_key: str,
        exhibit_id: int,
        display_order: int,
        active: bool,
        visible_from: datetime,
        visible_to: datetime,
        created_by: int,
    ) -> "Banner":
        banner = cls(
            id_=None,
            title=title,
            image_key=image_key,
            exhibit_id=exhibit_id,
            display_order=display_order,
            active=active,
            banner_type=BannerType.GENERAL,
            visible_from=visible_from,
            visible_to=visible_to,
            created_by=created_by,
        )
        banner.revise(
            title=title,
            exhibit_id=exhibit_id,
            display_order=display_order,
            active=active,
            visible_from=visible_from,
            visible_to=visible_to,
        )
        return banner

    def revise(
        self,
        *,
        title: str,
        exhibit_id: int,
        display_order: int,
        active: bool,
        visible_from: datetime,
        visible_to: datetime,
    ) -> None:

        if self.is_fixed:
            raise BannerError.fixed_not_editable()

        normalized_title = title.strip()
        if not normalized_title:
            raise BannerError.title_required()
        starts_at = to_utc(visible_from)
        ends_at = to_utc(visible_to)
        if starts_at >= ends_at:
            raise BannerError.invalid_period()
        self.title = normalized_title
        self.exhibit_id = exhibit_id
        self.display_order = display_order
        self.active = active
        self.visible_from = starts_at
        self.visible_to = ends_at

    def status_at(self, now: datetime) -> BannerStatus:

        if self.visible_from is None or self.visible_to is None:
            return BannerStatus.ONGOING

        if now < self.visible_from:
            return BannerStatus.UPCOMING
        if now >= self.visible_to:
            return BannerStatus.FINISHED
        return BannerStatus.ONGOING

    def is_visible_at(self, now: datetime) -> bool:
        return self.active and self.status_at(now) is BannerStatus.ONGOING

    def replace_image(self, image_key: str) -> str | None:
        previous_key = self.image_key
        self.image_key = image_key
        return previous_key

    def change_active(self, *, active: bool) -> None:
        self.active = active
