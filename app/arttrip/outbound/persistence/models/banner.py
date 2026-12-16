from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Column,
    Enum,
    ForeignKey,
    Identity,
    Integer,
    String,
    Table,
    and_,
    or_,
)

from arttrip.application.domain.banner.banner import Banner
from arttrip.application.domain.banner.banner_type import BannerType
from arttrip.outbound.persistence.registry import mapper_registry
from arttrip.outbound.persistence.timestamps import (
    created_at_column,
    updated_at_column,
)
from arttrip.outbound.persistence.types import TIMESTAMPTZ, list_enum_values

banner_table = Table(
    "banner",
    mapper_registry.metadata,
    Column("id", Integer, Identity(always=False), primary_key=True),
    Column("title", String(100), nullable=False),
    Column("subtitle", String(100), nullable=True),
    Column("image_key", String(1024), nullable=True),
    Column("exhibit_id", Integer, ForeignKey("exhibit.id"), nullable=True),
    Column("display_order", Integer, nullable=False),
    Column("active", Boolean, nullable=False),
    Column("button_label", String(100), nullable=True),
    Column(
        "banner_type",
        Enum(
            BannerType,
            name="banner_type",
            native_enum=False,
            length=50,
            create_constraint=True,
            validate_strings=True,
            values_callable=list_enum_values,
        ),
        nullable=False,
    ),
    Column("visible_from", TIMESTAMPTZ, nullable=True),
    Column("visible_to", TIMESTAMPTZ, nullable=True),
    Column("created_by", Integer, ForeignKey("users.id"), nullable=True),
    created_at_column(nullable=False),
    updated_at_column(nullable=True),
)

CheckConstraint(
    or_(
        banner_table.c.banner_type != BannerType.GENERAL,
        and_(
            banner_table.c.image_key.is_not(None),
            banner_table.c.exhibit_id.is_not(None),
            banner_table.c.visible_from.is_not(None),
            banner_table.c.visible_to.is_not(None),
            banner_table.c.created_by.is_not(None),
        ),
    ),
    name="general_required",
)
CheckConstraint(
    banner_table.c.visible_from < banner_table.c.visible_to,
    name="visible_period",
)
CheckConstraint(
    or_(
        banner_table.c.updated_at.is_(None),
        banner_table.c.created_at <= banner_table.c.updated_at,
    ),
    name="audit_time",
)


def map_banner_table() -> None:
    mapper_registry.map_imperatively(
        Banner,
        banner_table,
        properties={"_id": banner_table.c.id},
        exclude_properties=["created_at", "updated_at"],
    )
