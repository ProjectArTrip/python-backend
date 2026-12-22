from datetime import date
from types import TracebackType
from typing import Self
from unittest.mock import Mock

from arttrip.application.domain.exhibit.exhibit_import_services import (
    FetchOpenDataExhibitsService,
)
from arttrip.application.port.output.exhibit_port import ExhibitPort
from arttrip.application.port.output.exhibit_source_port import (
    ExhibitSourcePort,
    SourcedExhibit,
    SourcedExhibitPage,
)
from arttrip.application.port.output.unit_of_work import UnitOfWork


class RecordingExhibitSource(ExhibitSourcePort):
    def __init__(self, page: SourcedExhibitPage) -> None:
        self._page = page
        self.detail_requests: list[str] = []

    def fetch_page(self, *, page_no: int, size: int) -> SourcedExhibitPage:
        return self._page

    def fetch_detail(self, exhibit: SourcedExhibit) -> SourcedExhibit:
        self.detail_requests.append(exhibit.external_id)
        return exhibit


class ExhibitOnlyUnitOfWork(UnitOfWork):
    def __init__(self, exhibits: ExhibitPort) -> None:
        self.exhibits = exhibits

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        pass


def sourced(external_id: str, *, title: str, start_date: str) -> SourcedExhibit:
    return SourcedExhibit(
        source="TEST",
        external_id=external_id,
        title=title,
        description=None,
        poster_url=None,
        ticket_url=None,
        start_date=start_date,
        end_date=None,
        place_name="시립미술관",
        country="한국",
        region="서울",
        address=None,
        phone=None,
        latitude=None,
        longitude=None,
    )


class TestFetchOpenDataExhibitsService:
    def test_등록된_전시는_상세를_조회하지_않고_읽을_수_없는_날짜는_남긴다(
        self,
    ) -> None:
        # given
        source = RecordingExhibitSource(
            SourcedExhibitPage(
                items=(
                    sourced("1", title="등록됨", start_date="2026-12-01"),
                    sourced("2", title="등록됨", start_date="날짜 미정"),
                    sourced("3", title="새 전시", start_date="2026-12-01"),
                ),
                total_count=23,
            )
        )
        exhibits = Mock(spec=ExhibitPort)
        exhibits.find_existing_keys.return_value = {
            ("시립미술관", "등록됨", date(2026, 12, 1))
        }
        service = FetchOpenDataExhibitsService(
            uow=ExhibitOnlyUnitOfWork(exhibits), source=source, page_size=20
        )

        # when
        page = service.fetch_open_data_exhibits(1)

        # then
        assert source.detail_requests == ["2", "3"]
        assert [row.row_number for row in page.rows] == [22, 23]
        assert page.registered_count == 1
        assert page.checked_count == page.source_total_count == 23
