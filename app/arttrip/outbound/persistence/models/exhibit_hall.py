from sqlalchemy import (
    CheckConstraint,
    Column,
    Enum,
    Identity,
    Index,
    Integer,
    Numeric,
    String,
    Table,
)

from arttrip.application.domain.exhibit_hall.exhibit_hall import ExhibitHall
from arttrip.application.domain.exhibit_hall.exhibit_hall_type import ExhibitHallType
from arttrip.outbound.persistence.registry import mapper_registry
from arttrip.outbound.persistence.timestamps import (
    created_at_column,
    updated_at_column,
)
from arttrip.outbound.persistence.types import list_enum_values

exhibit_hall_table = Table(
    "exhibit_hall",
    mapper_registry.metadata,
    Column("id", Integer, Identity(always=False), primary_key=True),
    Column("name", String(255), nullable=False),
    Column("address", String(255), nullable=True),
    # 주소 조회에 실패해도 전시관은 저장하므로 비어 있을 수 있다
    Column("detail_address", String(255), nullable=True),
    Column("postal_code", String(255), nullable=True),
    Column("sido", String(255), nullable=True),
    Column("sigungu", String(255), nullable=True),
    Column("dong", String(255), nullable=True),
    Column("phone", String(255), nullable=True),
    Column("region", String(255), nullable=False),
    Column("country_code", String(2), nullable=False),
    Column("homepage_url", String(1024), nullable=True),
    Column("latitude", Numeric(9, 7), nullable=False),
    Column("longitude", Numeric(10, 7), nullable=False),
    Column("opening_hours", String(500), nullable=True),
    Column("closed_days", String(255), nullable=True),
    Column("image_key", String(512), nullable=True),
    Column(
        "hall_type",
        Enum(
            ExhibitHallType,
            name="hall_type",
            native_enum=False,
            length=50,
            create_constraint=True,
            validate_strings=True,
            values_callable=list_enum_values,
        ),
        nullable=True,
    ),
    created_at_column(nullable=True),
    updated_at_column(nullable=True),
    Index(None, "country_code", "region"),
)

CheckConstraint(exhibit_hall_table.c.latitude.between(-90, 90), name="latitude")
CheckConstraint(exhibit_hall_table.c.longitude.between(-180, 180), name="longitude")
CheckConstraint(
    exhibit_hall_table.c.country_code.regexp_match("^[A-Z]{2}$"),
    name="country_code_format",
)


def map_exhibit_hall_table() -> None:
    mapper_registry.map_imperatively(
        ExhibitHall,
        exhibit_hall_table,
        properties={"_id": exhibit_hall_table.c.id},
        exclude_properties=["created_at", "updated_at"],
    )
