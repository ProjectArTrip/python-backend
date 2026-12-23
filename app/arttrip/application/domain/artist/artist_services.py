from typing import Sequence

from arttrip.application.domain.artist.artist import Artist
from arttrip.application.port.input.artist.results import ArtistSummary
from arttrip.application.port.output.image_storage_port import ImageStoragePort
from arttrip.application.port.output.unit_of_work import UnitOfWork


def to_artist_summaries(
    uow: UnitOfWork, artists: Sequence[Artist], storage: ImageStoragePort
) -> tuple[ArtistSummary, ...]:
    keywords = uow.keywords.find_by_ids(
        {genre.keyword_id for artist in artists for genre in artist.genres}
    )
    genre_names = {keyword.id: keyword.name for keyword in keywords}
    return tuple(_to_artist_summary(artist, genre_names, storage) for artist in artists)


def _to_artist_summary(
    artist: Artist, genre_names: dict[int | None, str], storage: ImageStoragePort
) -> ArtistSummary:
    artist_id = artist.id
    if artist_id is None:
        raise RuntimeError("artist loaded from storage must have an id")
    return ArtistSummary(
        artist_id=artist_id,
        name=artist.name,
        genres=tuple(
            genre_names[keyword_id]
            for keyword_id in sorted(genre.keyword_id for genre in artist.genres)
        ),
        profile_image_url=(
            storage.public_url(artist.profile_image_key)
            if artist.profile_image_key is not None
            else None
        ),
    )
