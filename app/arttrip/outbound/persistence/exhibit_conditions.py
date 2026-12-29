from datetime import date

from sqlalchemy import ColumnElement, exists, or_, select

from arttrip.application.domain.exhibit.exhibit_filter import ExhibitFilter
from arttrip.outbound.persistence.models import (
    exhibit_hall_table,
    exhibit_keyword_table,
    exhibit_table,
    keyword_table,
)


def build_exhibit_conditions(criteria: ExhibitFilter) -> list[ColumnElement[bool]]:
    conditions: list[ColumnElement[bool]] = []

    if criteria.period_start is not None:
        conditions.append(exhibit_table.c.start_date >= criteria.period_start)
    if criteria.period_end is not None:
        conditions.append(
            or_(
                exhibit_table.c.end_date.is_(None),
                exhibit_table.c.end_date <= criteria.period_end,
            )
        )
    if criteria.ongoing_on is not None:
        conditions.append(exhibit_table.c.start_date <= criteria.ongoing_on)
        conditions.append(build_not_finished_condition(criteria.ongoing_on))

    hall_conditions: list[ColumnElement[bool]] = []
    if criteria.sido is not None:
        hall_conditions.append(exhibit_hall_table.c.sido == criteria.sido)
    if criteria.sigugun is not None:
        hall_conditions.append(
            or_(
                exhibit_hall_table.c.sigugun == criteria.sigugun,
                exhibit_hall_table.c.sigugun.startswith(
                    f"{criteria.sigugun} ", autoescape=True
                ),
            )
        )
    if hall_conditions:
        conditions.append(_hall_matches(*hall_conditions))

    for keyword_ids in (criteria.genre_ids, criteria.style_ids):
        if keyword_ids:
            conditions.append(
                has_keyword(exhibit_keyword_table.c.keyword_id.in_(keyword_ids))
            )

    if criteria.search_text is not None:
        text = criteria.search_text
        conditions.append(
            or_(
                exhibit_table.c.title.icontains(text, autoescape=True),
                _hall_matches(
                    or_(
                        exhibit_hall_table.c.name.icontains(text, autoescape=True),
                        exhibit_hall_table.c.sido.icontains(text, autoescape=True),
                        exhibit_hall_table.c.sigugun.icontains(text, autoescape=True),
                    )
                ),
                has_keyword(
                    exhibit_keyword_table.c.keyword_id.in_(
                        select(keyword_table.c.id).where(
                            keyword_table.c.name.icontains(text, autoescape=True)
                        )
                    )
                ),
            )
        )
    return conditions


def build_not_finished_condition(today: date) -> ColumnElement[bool]:
    return or_(
        exhibit_table.c.end_date.is_(None),
        exhibit_table.c.end_date >= today,
    )


def _hall_matches(*hall_conditions: ColumnElement[bool]) -> ColumnElement[bool]:
    return exists().where(
        exhibit_hall_table.c.id == exhibit_table.c.exhibit_hall_id, *hall_conditions
    )


def has_keyword(keyword_condition: ColumnElement[bool]) -> ColumnElement[bool]:
    return exists().where(
        exhibit_keyword_table.c.exhibit_id == exhibit_table.c.id, keyword_condition
    )
