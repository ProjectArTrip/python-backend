from decimal import Decimal
from typing import Final

from arttrip.application.domain.exhibit_hall.exceptions import ExhibitHallError
from arttrip.application.domain.exhibit_hall.exhibit_hall_type import ExhibitHallType

MAX_LATITUDE: Final = Decimal(90)
MAX_LONGITUDE: Final = Decimal(180)
SIDO_ALIASES: Final[dict[str, tuple[str, ...]]] = {
    "서울특별시": ("서울", "서울시"),
    "부산광역시": ("부산", "부산시"),
    "대구광역시": ("대구", "대구시"),
    "인천광역시": ("인천", "인천시"),
    "대전광역시": ("대전", "대전시"),
    "울산광역시": ("울산", "울산시"),
    "세종특별자치시": ("세종", "세종시"),
    "경기도": ("경기",),
    "강원특별자치도": ("강원", "강원도"),
    "충청북도": ("충북",),
    "충청남도": ("충남",),
    "전북특별자치도": ("전북", "전라북도"),
    "전남광주통합특별시": ("광주", "광주광역시", "광주특별시", "전남", "전라남도"),
    "경상북도": ("경북",),
    "경상남도": ("경남",),
    "제주특별자치도": ("제주", "제주도"),
}
SIDO_BY_NAME: Final[dict[str, str]] = {
    alias: name for name, aliases in SIDO_ALIASES.items() for alias in (name, *aliases)
}


class ExhibitHall:
    def __init__(
        self,
        *,
        id_: int | None,
        name: str,
        address: str | None,
        detail_address: str | None,
        postal_code: str | None,
        sido: str | None,
        sigugun: str | None,
        dongmyun: str | None,
        phone: str | None,
        homepage_url: str | None,
        latitude: Decimal,
        longitude: Decimal,
        opening_hours: str | None,
        closed_days: str | None,
        image_key: str | None,
        hall_type: ExhibitHallType | None,
    ) -> None:
        self._id = id_
        self.name = name
        self.address = address
        self.detail_address = detail_address
        self.postal_code = postal_code
        self.sido = sido
        self.sigugun = sigugun
        self.dongmyun = dongmyun
        self.phone = phone
        self.homepage_url = homepage_url
        self.latitude = latitude
        self.longitude = longitude
        self.opening_hours = opening_hours
        self.closed_days = closed_days
        self.image_key = image_key
        self.hall_type = hall_type

    @property
    def id(self) -> int | None:
        return self._id

    @classmethod
    def create(
        cls,
        *,
        name: str,
        address: str | None,
        opening_hours: str | None,
        phone: str | None,
        latitude: Decimal,
        longitude: Decimal,
    ) -> "ExhibitHall":
        hall = cls(
            id_=None,
            name=name,
            address=address,
            detail_address=None,
            postal_code=None,
            sido=None,
            sigugun=None,
            dongmyun=None,
            phone=phone,
            homepage_url=None,
            latitude=latitude,
            longitude=longitude,
            opening_hours=opening_hours,
            closed_days=None,
            image_key=None,
            hall_type=None,
        )
        hall.revise(
            name=name,
            address=address,
            opening_hours=opening_hours,
            phone=phone,
            latitude=latitude,
            longitude=longitude,
        )
        return hall

    def revise(
        self,
        *,
        name: str,
        address: str | None,
        opening_hours: str | None,
        phone: str | None,
        latitude: Decimal,
        longitude: Decimal,
    ) -> None:
        if not name.strip():
            raise ExhibitHallError.name_required()
        if abs(latitude) > MAX_LATITUDE or abs(longitude) > MAX_LONGITUDE:
            raise ExhibitHallError.invalid_coordinates()
        self.name = name.strip()
        self.sido, self.sigugun = read_sido_and_sigugun(address)
        self.address = address
        self.opening_hours = opening_hours
        self.phone = phone
        self.latitude = latitude
        self.longitude = longitude


def read_sido_and_sigugun(address: str | None) -> tuple[str | None, str | None]:
    words = address.split() if address is not None else []
    sido = SIDO_BY_NAME.get(words[0]) if words else None
    if sido is None:
        return None, None
    if len(words) < 2 or not words[1].endswith(("시", "군", "구")):
        return sido, None
    sigugun = words[1]
    if len(words) > 2 and sigugun.endswith("시") and words[2].endswith("구"):
        sigugun = f"{sigugun} {words[2]}"
    return sido, sigugun
