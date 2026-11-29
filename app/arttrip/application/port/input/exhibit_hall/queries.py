from dataclasses import dataclass


@dataclass(frozen=True)
class SearchExhibitHallsQuery:
    keyword: str | None
    page: int
    size: int
