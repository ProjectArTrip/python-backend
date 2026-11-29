from dataclasses import dataclass


@dataclass(frozen=True)
class SearchVenuesQuery:
    keyword: str | None
    page: int
    size: int
