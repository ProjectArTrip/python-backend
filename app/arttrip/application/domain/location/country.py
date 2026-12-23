from typing import Final

DEFAULT_COUNTRY_CODE: Final = "KR"


class Country:
    def __init__(
        self, *, id_: int | None, code: str, name: str, display_order: int
    ) -> None:
        self._id = id_
        self.code = code
        self.name = name
        self.display_order = display_order

    @property
    def id(self) -> int | None:
        return self._id

    @property
    def is_domestic(self) -> bool:
        return self.code == DEFAULT_COUNTRY_CODE
