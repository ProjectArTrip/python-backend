from dataclasses import dataclass, field
from datetime import date

from arttrip.application.domain.exhibit.exceptions import ExhibitError


@dataclass(frozen=True)
class ExhibitFilter:
    search_text: str | None = None
    period_start: date | None = None
    period_end: date | None = None
    regions: frozenset[str] = field(default_factory=frozenset)
    sidos: frozenset[str] = field(default_factory=frozenset)
    cities: frozenset[str] = field(default_factory=frozenset)
    genre_ids: frozenset[int] = field(default_factory=frozenset)
    style_ids: frozenset[int] = field(default_factory=frozenset)

    def __post_init__(self) -> None:
        if (
            self.period_start is not None
            and self.period_end is not None
            and self.period_start > self.period_end
        ):
            raise ExhibitError.invalid_period()
