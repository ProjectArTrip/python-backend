from collections.abc import Collection
from datetime import date

from sqlalchemy import ColumnElement, and_, func, or_, select
from sqlalchemy.orm import Session

from arttrip.application.domain.exhibit.exhibit_filter import ExhibitFilter
from arttrip.application.domain.exhibit_hall.exhibit_hall import ExhibitHall
from arttrip.application.domain.location.country import DEFAULT_COUNTRY_CODE
from arttrip.application.port.output.exhibit_hall_port import ExhibitHallPort
from arttrip.outbound.persistence.exhibit_conditions import build_exhibit_conditions
from arttrip.outbound.persistence.models import exhibit_hall_table, exhibit_table


class ExhibitHallAdapter(ExhibitHallPort):
    def __init__(self, session: Session) -> None:
        self._session = session

    def find_hall_by_name(self, name: str) -> ExhibitHall | None:
        statement = (
            select(ExhibitHall)
            .where(exhibit_hall_table.c.name == name)
            .order_by(exhibit_hall_table.c.id)
        )
        return self._session.scalars(statement).first()

    def find_halls_by_names(self, names: Collection[str]) -> list[ExhibitHall]:
        if not names:
            return []
        statement = (
            select(ExhibitHall)
            .where(exhibit_hall_table.c.name.in_(names))
            .order_by(exhibit_hall_table.c.id)
        )
        return list(self._session.scalars(statement).all())

    def list_halls_with_ongoing(
        self, *, today: date, limit: int
    ) -> list[tuple[ExhibitHall, int]]:
        ongoing_count = func.count(exhibit_table.c.id).label("ongoing_count")
        statement = (
            select(ExhibitHall, ongoing_count)
            .join(exhibit_table, _is_ongoing_in_hall(today))
            .where(*_hall_conditions(keyword=None, region=None))
            .group_by(exhibit_hall_table.c.id)
            .order_by(ongoing_count.desc(), exhibit_hall_table.c.id.asc())
            .limit(limit)
        )
        return [(hall, count) for hall, count in self._session.execute(statement)]

    def list_halls(
        self,
        *,
        today: date,
        keyword: str | None,
        region: str | None,
        offset: int,
        limit: int,
    ) -> list[tuple[ExhibitHall, int]]:
        ongoing_count = func.count(exhibit_table.c.id).label("ongoing_count")
        statement = (
            select(ExhibitHall, ongoing_count)
            .outerjoin(exhibit_table, _is_ongoing_in_hall(today))
            .where(*_hall_conditions(keyword=keyword, region=region))
            .group_by(exhibit_hall_table.c.id)
            .order_by(ongoing_count.desc(), exhibit_hall_table.c.id.asc())
            .offset(offset)
            .limit(limit)
        )
        return [(hall, count) for hall, count in self._session.execute(statement)]

    def count_halls(self, *, keyword: str | None, region: str | None) -> int:
        statement = (
            select(func.count())
            .select_from(exhibit_hall_table)
            .where(*_hall_conditions(keyword=keyword, region=region))
        )
        return self._session.scalar(statement) or 0


def _hall_conditions(
    *, keyword: str | None, region: str | None
) -> list[ColumnElement[bool]]:
    conditions: list[ColumnElement[bool]] = [
        exhibit_hall_table.c.country_code == DEFAULT_COUNTRY_CODE
    ]
    if region is not None:
        conditions.append(exhibit_hall_table.c.region == region)
    if keyword is not None:
        conditions.append(
            or_(
                exhibit_hall_table.c.name.icontains(keyword, autoescape=True),
                exhibit_hall_table.c.region.icontains(keyword, autoescape=True),
            )
        )
    return conditions


def _is_ongoing_in_hall(today: date) -> ColumnElement[bool]:
    return and_(
        exhibit_table.c.exhibit_hall_id == exhibit_hall_table.c.id,
        *build_exhibit_conditions(ExhibitFilter(period_start=today, period_end=today)),
    )
