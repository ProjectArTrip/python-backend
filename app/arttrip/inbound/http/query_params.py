from typing import Annotated, Final

from pydantic import Field

SEARCH_TEXT_MAX_LENGTH: Final = 50
REGION_MAX_LENGTH: Final = 255
REGION_PATTERN: Final = r"^\S(?:.*\S)?$"

SearchText = Annotated[str | None, Field(max_length=SEARCH_TEXT_MAX_LENGTH)]
Region = Annotated[
    str | None,
    Field(min_length=1, max_length=REGION_MAX_LENGTH, pattern=REGION_PATTERN),
]
RegionName = Annotated[
    str,
    Field(min_length=1, max_length=REGION_MAX_LENGTH, pattern=REGION_PATTERN),
]
