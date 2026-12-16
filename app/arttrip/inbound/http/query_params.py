from typing import Annotated, Final

from fastapi import Query
from pydantic import Field

SEARCH_TEXT_MAX_LENGTH: Final = 50
REGION_MAX_LENGTH: Final = 255
REGION_PATTERN: Final = r"^\S(?:.*\S)?$"
COUNTRY_CODE_PATTERN: Final = "^[A-Za-z]{2}$"

SearchTextParam = Annotated[str | None, Query(max_length=SEARCH_TEXT_MAX_LENGTH)]

SearchText = Annotated[str | None, Field(max_length=SEARCH_TEXT_MAX_LENGTH)]
Region = Annotated[
    str | None,
    Field(min_length=1, max_length=REGION_MAX_LENGTH, pattern=REGION_PATTERN),
]
CountryCode = Annotated[str | None, Field(pattern=COUNTRY_CODE_PATTERN)]
