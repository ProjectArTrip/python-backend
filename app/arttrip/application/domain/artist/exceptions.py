from arttrip.application.util.exception import DomainException


class ArtistError(DomainException):
    @classmethod
    def name_required(cls) -> "ArtistError":
        return cls(code="ARTIST_NAME_REQUIRED", message="작가 이름을 입력하세요.")
