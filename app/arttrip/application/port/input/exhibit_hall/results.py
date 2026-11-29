from dataclasses import dataclass
from decimal import Decimal

from arttrip.application.domain.exhibit_hall.exhibit_hall_type import ExhibitHallType


@dataclass(frozen=True)
class ExhibitHallSearchItem:
    exhibit_hall_id: int
    name: str
    region: str
    latitude: Decimal
    longitude: Decimal
    ongoing_exhibit_count: int
    image_url: str | None
    hall_type: ExhibitHallType | None
