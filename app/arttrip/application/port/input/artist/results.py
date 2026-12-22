from dataclasses import dataclass


@dataclass(frozen=True)
class ArtistSummary:
    artist_id: int
    name: str
    genres: tuple[str, ...]
    profile_image_url: str | None
