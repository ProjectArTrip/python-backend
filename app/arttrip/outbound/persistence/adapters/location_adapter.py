from sqlalchemy import select
from sqlalchemy.orm import Session

from arttrip.application.domain.location.region import Region
from arttrip.application.port.output.location_port import LocationPort
from arttrip.outbound.persistence.models import region_table


class LocationAdapter(LocationPort):
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_regions(self) -> list[Region]:
        statement = select(Region).order_by(region_table.c.display_order)
        return list(self._session.scalars(statement).all())
