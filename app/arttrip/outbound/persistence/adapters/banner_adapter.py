from datetime import datetime

from sqlalchemy import and_, func, or_, select
from sqlalchemy.orm import Session

from arttrip.application.domain.banner.banner import Banner
from arttrip.application.port.output.banner_port import BannerPort
from arttrip.outbound.persistence.models import banner_table


class BannerAdapter(BannerPort):
    def __init__(self, session: Session) -> None:
        self._session = session

    def add(self, banner: Banner) -> None:
        self._session.add(banner)
        self._session.flush()

    def list_page(self, *, offset: int, limit: int) -> list[Banner]:
        statement = (
            select(Banner)
            .order_by(banner_table.c.display_order, banner_table.c.id)
            .offset(offset)
            .limit(limit)
        )
        return list(self._session.scalars(statement))

    def count(self) -> int:
        statement = select(func.count()).select_from(banner_table)
        return self._session.scalar(statement) or 0

    def find_by_id(self, banner_id: int) -> Banner | None:
        return self._session.get(Banner, banner_id)

    def find_by_id_for_update(self, banner_id: int) -> Banner | None:
        return self._session.get(Banner, banner_id, with_for_update=True)

    def remove(self, banner: Banner) -> None:
        self._session.delete(banner)

    def list_all(self) -> list[Banner]:
        statement = select(Banner).order_by(
            banner_table.c.display_order, banner_table.c.id
        )
        return list(self._session.scalars(statement))

    def list_visible(self, now: datetime) -> list[Banner]:
        # Banner.status_at 과 같은 조건. 기간이 하나라도 비면 노출 중이다
        statement = (
            select(Banner)
            .where(
                banner_table.c.active.is_(True),
                or_(
                    banner_table.c.visible_from.is_(None),
                    banner_table.c.visible_to.is_(None),
                    and_(
                        banner_table.c.visible_from <= now,
                        banner_table.c.visible_to > now,
                    ),
                ),
            )
            .order_by(banner_table.c.display_order, banner_table.c.id)
        )
        return list(self._session.scalars(statement))
