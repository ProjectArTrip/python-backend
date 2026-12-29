from typing import Annotated, Final

from pydantic import Field

SEARCH_TEXT_MAX_LENGTH: Final = 50
AREA_NAME_MAX_LENGTH: Final = 255
AREA_NAME_PATTERN: Final = r"^\S(?:.*\S)?$"

SearchText = Annotated[str | None, Field(max_length=SEARCH_TEXT_MAX_LENGTH)]
AreaName = Annotated[
    str | None,
    Field(min_length=1, max_length=AREA_NAME_MAX_LENGTH, pattern=AREA_NAME_PATTERN),
]
