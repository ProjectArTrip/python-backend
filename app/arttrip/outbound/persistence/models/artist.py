from sqlalchemy import (
    Column,
    ForeignKey,
    Identity,
    Integer,
    String,
    Table,
    UniqueConstraint,
)
from sqlalchemy.orm import relationship

from arttrip.application.domain.artist.artist import Artist
from arttrip.application.domain.artist.artist_keyword import ArtistKeyword
from arttrip.outbound.persistence.registry import mapper_registry
from arttrip.outbound.persistence.timestamps import created_at_column

artist_table = Table(
    "artist",
    mapper_registry.metadata,
    Column("id", Integer, Identity(always=False), primary_key=True),
    Column("name", String(255), nullable=False),
    Column("profile_image_key", String(255), nullable=True),
    Column("user_id", Integer, ForeignKey("users.id"), nullable=True, unique=True),
    created_at_column(nullable=False),
)

artist_keyword_table = Table(
    "artist_keyword",
    mapper_registry.metadata,
    Column("id", Integer, Identity(always=False), primary_key=True),
    Column("artist_id", Integer, ForeignKey("artist.id"), nullable=False),
    Column("keyword_id", Integer, ForeignKey("keyword.id"), nullable=False),
    created_at_column(nullable=False),
    UniqueConstraint("artist_id", "keyword_id"),
)


def map_artist_table() -> None:
    mapper_registry.map_imperatively(
        Artist,
        artist_table,
        properties={
            "_id": artist_table.c.id,
            "registered_at": artist_table.c.created_at,
            "genres": relationship(
                "ArtistKeyword",
                back_populates="artist",
                cascade="all, delete-orphan",
                lazy="selectin",
            ),
        },
    )


def map_artist_keyword_table() -> None:
    mapper_registry.map_imperatively(
        ArtistKeyword,
        artist_keyword_table,
        properties={
            "_id": artist_keyword_table.c.id,
            "artist": relationship("Artist", back_populates="genres"),
        },
        exclude_properties=["created_at"],
    )
