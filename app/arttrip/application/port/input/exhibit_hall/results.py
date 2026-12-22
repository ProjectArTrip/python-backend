from dataclasses import dataclass


@dataclass(frozen=True)
class ExhibitHallSearchItem:
    exhibit_hall_id: int
    name: str
    region: str
    ongoing_exhibit_count: int
    image_url: str | None
