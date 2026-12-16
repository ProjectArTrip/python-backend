from typing import Any, Self

from pydantic import BaseModel, BeforeValidator, ConfigDict
from pydantic.alias_generators import to_camel

from arttrip.application.port.input.pagination import OffsetPage
from arttrip.inbound.http.pagination import (
    DEFAULT_PAGE_SIZE,
    AdminPageSize,
    PageIndex,
    PageSize,
)


class ApiModel(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, validate_by_name=True)


def _uppercase(value: object) -> object:
    return value.upper() if isinstance(value, str) else value


CaseInsensitive = BeforeValidator(_uppercase)


class PageResponse[ItemT](ApiModel):
    items: list[ItemT]
    page: int
    size: int
    total_pages: int
    total_elements: int
    first: bool
    last: bool

    @classmethod
    def of(cls, result: OffsetPage[Any], items: list[ItemT]) -> Self:
        return cls(
            items=items,
            page=result.page,
            size=result.size,
            total_pages=result.total_pages,
            total_elements=result.total_elements,
            first=result.is_first,
            last=result.is_last,
        )


class AdminPageParams(ApiModel):
    page: PageIndex = 0
    size: AdminPageSize = DEFAULT_PAGE_SIZE


# 앱 사용자용. 관리자용과 size 상한만 다르다 (PageSize 는 MAX_PAGE_SIZE 까지)
class PageParams(ApiModel):
    page: PageIndex = 0
    size: PageSize = DEFAULT_PAGE_SIZE
