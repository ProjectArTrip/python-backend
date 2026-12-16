from dataclasses import dataclass


@dataclass(frozen=True)
class CursorPage[T]:
    items: tuple[T, ...]
    next_cursor: int | None

    @property
    def has_next(self) -> bool:
        return self.next_cursor is not None


@dataclass(frozen=True)
class PageRequest:
    page: int
    size: int

    @property
    def offset(self) -> int:
        return self.page * self.size

    def __post_init__(self) -> None:
        if self.page < 0 or self.size < 1:
            raise ValueError("page must be >= 0 and size must be >= 1")


@dataclass(frozen=True)
class OffsetPage[T]:
    items: tuple[T, ...]
    page: int
    size: int
    total_elements: int

    @property
    def total_pages(self) -> int:
        return -(-self.total_elements // self.size)

    @property
    def is_first(self) -> bool:
        return self.page == 0

    @property
    def is_last(self) -> bool:
        return self.page >= self.total_pages - 1
