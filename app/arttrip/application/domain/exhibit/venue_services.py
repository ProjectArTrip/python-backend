from datetime import UTC, datetime

from arttrip.application.domain.exhibit.exhibit_hall import ExhibitHall
from arttrip.application.port.input.pagination import OffsetPage
from arttrip.application.port.input.venue.queries import SearchVenuesQuery
from arttrip.application.port.input.venue.results import VenueSummary
from arttrip.application.port.input.venue.use_cases import SearchVenuesUseCase
from arttrip.application.port.output.unit_of_work import UnitOfWork
from arttrip.application.util.service_date import to_service_date


class SearchVenuesService(SearchVenuesUseCase):
    def __init__(self, *, uow: UnitOfWork) -> None:
        self._uow = uow

    def search_venues(self, query: SearchVenuesQuery) -> OffsetPage[VenueSummary]:
        today = to_service_date(datetime.now(UTC))
        with self._uow as uow:
            total = uow.exhibits.count_halls_with_ongoing(
                today=today, keyword=query.keyword
            )
            rows = uow.exhibits.list_halls_with_ongoing(
                today=today,
                keyword=query.keyword,
                offset=query.page * query.size,
                limit=query.size,
            )
            return OffsetPage(
                items=tuple(to_venue_summary(hall, count) for hall, count in rows),
                page=query.page,
                size=query.size,
                total_elements=total,
            )


def to_venue_summary(hall: ExhibitHall, ongoing_exhibit_count: int) -> VenueSummary:
    hall_id = hall.id
    if hall_id is None:
        raise RuntimeError("exhibit hall loaded from storage must have an id")
    return VenueSummary(
        venue_id=hall_id,
        name=hall.name,
        region=hall.region,
        latitude=hall.latitude,
        longitude=hall.longitude,
        ongoing_exhibit_count=ongoing_exhibit_count,
    )
