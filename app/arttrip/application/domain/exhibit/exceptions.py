from arttrip.application.util.exception import DomainException, ErrorCode


class ExhibitError(DomainException):
    @classmethod
    def not_found(cls) -> "ExhibitError":
        return cls(
            code="EXHIBIT_NOT_FOUND",
            message="전시를 찾을 수 없습니다.",
            error_code=ErrorCode.NOT_FOUND,
        )

    @classmethod
    def invalid_period(cls) -> "ExhibitError":
        return cls(
            code="EXHIBIT_PERIOD_INVALID",
            message="조회 시작일과 종료일을 올바르게 입력하세요.",
        )

    @classmethod
    def title_required(cls) -> "ExhibitError":
        return cls(code="EXHIBIT_TITLE_REQUIRED", message="전시 제목을 입력하세요.")

    @classmethod
    def invalid_schedule(cls) -> "ExhibitError":
        return cls(
            code="EXHIBIT_SCHEDULE_INVALID",
            message="전시 시작일은 종료일보다 늦을 수 없습니다.",
        )

    @classmethod
    def unknown_keyword(cls) -> "ExhibitError":
        return cls(
            code="EXHIBIT_KEYWORD_UNKNOWN",
            message="등록되지 않은 장르 또는 스타일입니다.",
        )

    @classmethod
    def duplicate(cls) -> "ExhibitError":
        return cls(
            code="EXHIBIT_DUPLICATE",
            message="같은 전시관에 같은 제목과 시작일의 전시가 이미 있습니다.",
            error_code=ErrorCode.ALREADY_EXISTS,
        )

    @classmethod
    def unknown_region(cls) -> "ExhibitError":
        return cls(
            code="EXHIBIT_REGION_UNKNOWN",
            message="지원하지 않는 지역입니다.",
        )

    @classmethod
    def invalid_cursor(cls) -> "ExhibitError":
        return cls(
            code="EXHIBIT_CURSOR_INVALID",
            message="다음 쪽 정보가 올바르지 않습니다. 처음부터 다시 조회하세요.",
        )

    @classmethod
    def source_unavailable(cls) -> "ExhibitError":
        return cls(
            code="EXHIBIT_SOURCE_UNAVAILABLE",
            message="공공데이터에서 전시 정보를 가져올 수 없습니다. 잠시 후 다시 시도해 주세요.",
            error_code=ErrorCode.UNAVAILABLE,
        )
