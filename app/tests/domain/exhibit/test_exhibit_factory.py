from unittest.mock import Mock

import pytest
from arttrip.application.domain.exhibit.exhibit_factory import resolve_country
from arttrip.application.domain.location.country import (
    DEFAULT_COUNTRY_CODE,
    Country,
)
from arttrip.application.port.output.location_port import LocationPort
from arttrip.application.port.output.unit_of_work import UnitOfWork
from arttrip.application.util.exception import DomainException


class TestResolveCountry:
    def test_해외로_표시한_전시에_한국을_고르면_거부한다(self) -> None:
        locations = Mock(spec=LocationPort)
        locations.find_country_by_name.return_value = Country(
            id_=1, code=DEFAULT_COUNTRY_CODE, name="한국", display_order=0
        )
        uow = Mock(spec=UnitOfWork, locations=locations)

        with pytest.raises(DomainException) as raised:
            resolve_country(uow, name="한국", is_domestic=False)

        assert raised.value.code == "EXHIBIT_COUNTRY_DOMESTIC_MISMATCH"
