from datetime import UTC, datetime

import pytest
from arttrip.application.domain.artist.artist import Artist
from arttrip.application.domain.artist.exceptions import ArtistError
from arttrip.application.domain.keyword.keyword import Keyword
from arttrip.application.domain.keyword.keyword_type import KeywordType

NOW = datetime(2026, 9, 13, 12, 0, tzinfo=UTC)
GENRE = Keyword(id_=1, name="회화", keyword_type=KeywordType.GENRE)


class TestArtist:
    def test_공백뿐인_이름은_등록되지_않는다(self) -> None:
        # when
        with pytest.raises(ArtistError) as raised:
            Artist.register(
                name="   ",
                profile_image_key=None,
                user_id=None,
                genres=[GENRE],
                now=NOW,
            )

        # then
        assert raised.value.code == "ARTIST_NAME_REQUIRED"
