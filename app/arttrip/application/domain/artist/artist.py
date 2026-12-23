from collections.abc import Sequence
from datetime import datetime

from arttrip.application.domain.artist.artist_keyword import ArtistKeyword
from arttrip.application.domain.keyword.keyword import Keyword
from arttrip.application.util.utc import to_utc


class Artist:
    def __init__(
        self,
        *,
        id_: int | None,
        user_id: int,
        registered_at: datetime,
    ) -> None:
        self._id = id_
        self.user_id = user_id
        self.registered_at = to_utc(registered_at)
        self.genres: list[ArtistKeyword] = []

    @property
    def id(self) -> int | None:
        return self._id

    @classmethod
    def register(
        cls,
        *,
        user_id: int,
        genres: Sequence[Keyword],
        now: datetime,
    ) -> "Artist":
        artist = cls(id_=None, user_id=user_id, registered_at=now)
        genre_ids = sorted({k.id for k in genres if k.id is not None})
        artist.genres.extend(
            ArtistKeyword(id_=None, keyword_id=keyword_id) for keyword_id in genre_ids
        )
        return artist
