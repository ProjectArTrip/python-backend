from sqlalchemy import select
from sqlalchemy.orm import Session

from arttrip.application.domain.artist.artist import Artist
from arttrip.application.port.output.artist_port import ArtistPort
from arttrip.outbound.persistence.models import artist_table


class ArtistAdapter(ArtistPort):
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_recent(self, *, limit: int) -> list[Artist]:
        statement = (
            select(Artist)
            .order_by(artist_table.c.created_at.desc(), artist_table.c.id.desc())
            .limit(limit)
        )
        return list(self._session.scalars(statement))

    def add(self, artist: Artist) -> None:
        self._session.add(artist)
