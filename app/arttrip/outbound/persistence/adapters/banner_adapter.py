from sqlalchemy import func, select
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

    def remove(self, banner: Banner) -> None:
        self._session.delete(banner)

    def list_all(self) -> list[Banner]:
        statement = select(Banner).order_by(
            banner_table.c.display_order, banner_table.c.id
        )
        return list(self._session.scalars(statement))
