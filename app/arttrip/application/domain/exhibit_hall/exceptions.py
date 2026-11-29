from arttrip.application.util.exception import DomainException


class ExhibitHallError(DomainException):
    @classmethod
    def name_required(cls) -> "ExhibitHallError":
        return cls(
            code="EXHIBIT_HALL_NAME_REQUIRED", message="전시관 이름을 입력하세요."
        )

    @classmethod
    def invalid_coordinates(cls) -> "ExhibitHallError":
        return cls(
            code="EXHIBIT_HALL_COORDINATES_INVALID",
            message="위도와 경도를 올바르게 입력하세요.",
        )
