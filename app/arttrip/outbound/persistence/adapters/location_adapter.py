from sqlalchemy import select
from sqlalchemy.orm import Session

from arttrip.application.domain.location.sido import Sido
from arttrip.application.port.output.location_port import LocationPort
from arttrip.outbound.persistence.models import sido_table


class LocationAdapter(LocationPort):
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_sidos(self) -> list[Sido]:
        statement = select(Sido).order_by(sido_table.c.display_order)
        return list(self._session.scalars(statement).all())
