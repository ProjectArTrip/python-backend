from datetime import UTC, datetime

from arttrip.application.domain.exhibit_hall.exhibit_hall import ExhibitHall
from arttrip.application.port.input.exhibit_hall.queries import SearchExhibitHallsQuery
from arttrip.application.port.input.exhibit_hall.results import ExhibitHallSearchItem
from arttrip.application.port.input.exhibit_hall.use_cases import (
    SearchExhibitHallsUseCase,
)
from arttrip.application.port.input.pagination import OffsetPage
from arttrip.application.port.output.image_storage_port import ImageStoragePort
from arttrip.application.port.output.unit_of_work import UnitOfWork
from arttrip.application.util.service_date import to_service_date


class SearchExhibitHallsService(SearchExhibitHallsUseCase):
    def __init__(self, *, uow: UnitOfWork, storage: ImageStoragePort) -> None:
        self._uow = uow
        self._storage = storage

    def search_exhibit_halls(
        self, query: SearchExhibitHallsQuery
    ) -> OffsetPage[ExhibitHallSearchItem]:
        today = to_service_date(datetime.now(UTC))
        with self._uow as uow:
            total = uow.exhibit_halls.count_halls(
                keyword=query.keyword, region=query.region
            )
            rows = uow.exhibit_halls.list_halls(
                today=today,
                keyword=query.keyword,
                region=query.region,
                offset=query.paging.offset,
                limit=query.paging.size,
            )
            return OffsetPage(
                items=tuple(
                    to_exhibit_hall_search_item(hall, count, self._storage)
                    for hall, count in rows
                ),
                page=query.paging.page,
                size=query.paging.size,
                total_elements=total,
            )


def to_exhibit_hall_search_item(
    hall: ExhibitHall, ongoing_exhibit_count: int, storage: ImageStoragePort
) -> ExhibitHallSearchItem:
    hall_id = hall.id
    if hall_id is None:
        raise RuntimeError("exhibit hall loaded from storage must have an id")
    return ExhibitHallSearchItem(
        exhibit_hall_id=hall_id,
        name=hall.name,
        region=hall.region,
        sido=hall.sido,
        city=hall.sigugun,
        ongoing_exhibit_count=ongoing_exhibit_count,
        image_url=(
            storage.public_url(hall.image_key) if hall.image_key is not None else None
        ),
        hall_type=hall.hall_type,
    )
