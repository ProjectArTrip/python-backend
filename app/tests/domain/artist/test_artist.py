from datetime import UTC, datetime

from arttrip.application.domain.artist.artist import Artist
from arttrip.application.domain.keyword.keyword import Keyword
from arttrip.application.domain.keyword.keyword_type import KeywordType

NOW = datetime(2026, 9, 13, 12, 0, tzinfo=UTC)
GENRE = Keyword(id_=1, name="회화", keyword_type=KeywordType.GENRE)


class TestArtist:
    def test_같은_장르를_두_번_넘겨도_한_번만_등록된다(self) -> None:
        # when
        artist = Artist.register(user_id=1, genres=[GENRE, GENRE], now=NOW)

        # then
        assert [genre.keyword_id for genre in artist.genres] == [1]
