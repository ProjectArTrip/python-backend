from dataclasses import dataclass

from arttrip.application.port.input.pagination import PageRequest


@dataclass(frozen=True)
class SearchExhibitHallsQuery:
    keyword: str | None
    region: str | None
    paging: PageRequest
