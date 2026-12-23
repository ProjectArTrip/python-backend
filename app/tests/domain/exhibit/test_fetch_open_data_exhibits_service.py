from datetime import date
from decimal import Decimal
from types import TracebackType
from typing import Self
from unittest.mock import Mock

from arttrip.application.domain.exhibit.exhibit_import_services import (
    FetchOpenDataExhibitsService,
    ImportExhibitsService,
)
from arttrip.application.domain.exhibit.exhibit_status_policy import ExhibitStatusPolicy
from arttrip.application.domain.location.country import Country
from arttrip.application.port.input.exhibit.commands import (
    CreateExhibitCommand,
    ExhibitImportRow,
)
from arttrip.application.port.output.exhibit_hall_port import ExhibitHallPort
from arttrip.application.port.output.exhibit_port import ExhibitPort
from arttrip.application.port.output.exhibit_source_port import (
    ExhibitSourcePort,
    SourcedExhibit,
    SourcedExhibitPage,
)
from arttrip.application.port.output.location_port import LocationPort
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


def import_row(
    row_number: int, *, title: str, country_name: str = "한국"
) -> ExhibitImportRow:
    return ExhibitImportRow(
        row_number=row_number,
        exhibit=CreateExhibitCommand(
            title=title,
            description=None,
            poster_url=None,
            ticket_url=None,
            start_date=date(2026, 12, 1),
            end_date=None,
            hall_name="시립미술관",
            country_name=country_name,
            region="서울",
            address=None,
            opening_hours=None,
            phone=None,
            latitude=Decimal("37.5"),
            longitude=Decimal("127.0"),
            genre_names=frozenset(),
            style_names=frozenset(),
            is_domestic=None,
        ),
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


class TestImportExhibitsService:
    def test_오류_행과_중복_행은_저장하지_않는다(self) -> None:
        exhibits = Mock(spec=ExhibitPort)
        exhibits.find_existing_keys.return_value = {
            ("시립미술관", "등록됨", date(2026, 12, 1))
        }
        locations = Mock(spec=LocationPort)
        locations.map_countries_by_name.return_value = {
            "한국": Country(id_=1, code="KR", name="한국", display_order=1)
        }
        exhibit_halls = Mock(spec=ExhibitHallPort)
        exhibit_halls.find_halls_by_names.return_value = []
        uow = ExhibitOnlyUnitOfWork(exhibits)
        uow.locations = locations
        uow.exhibit_halls = exhibit_halls
        service = ImportExhibitsService(
            uow=uow, status_policy=ExhibitStatusPolicy(ending_soon_days=7)
        )

        result = service.import_exhibits(
            [
                import_row(1, title="새 전시"),
                import_row(2, title="국가 오류", country_name="없는 나라"),
                import_row(3, title="등록됨"),
                import_row(4, title="새 전시"),
            ],
            skip_invalid=True,
        )

        saved = exhibits.add_all.call_args.args[0]
        assert [exhibit.title for exhibit in saved] == ["새 전시"]
        assert [issue.row_number for issue in result.issues] == [2]
        assert result.skipped_row_numbers == (3, 4)
