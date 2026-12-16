from arttrip.application.util.exception import DomainException, ErrorCode


class BannerError(DomainException):
    @classmethod
    def title_required(cls) -> "BannerError":
        return cls(code="BANNER_TITLE_REQUIRED", message="배너 이름을 입력하세요.")

    @classmethod
    def invalid_period(cls) -> "BannerError":
        return cls(
            code="BANNER_PERIOD_INVALID",
            message="노출 시작 시각은 종료 시각보다 빨라야 합니다.",
        )

    @classmethod
    def not_found(cls) -> "BannerError":
        return cls(
            code="BANNER_NOT_FOUND",
            message="배너를 찾을 수 없습니다.",
            error_code=ErrorCode.NOT_FOUND,
        )

    @classmethod
    def fixed_not_editable(cls) -> "BannerError":
        return cls(
            code="BANNER_FIXED_NOT_EDITABLE",
            message="고정 배너는 수정하거나 삭제할 수 없습니다.",
        )

    @classmethod
    def invalid_order(cls) -> "BannerError":
        return cls(
            code="BANNER_ORDER_INVALID",
            message="순서에는 모든 배너를 한 번씩 담아야 합니다.",
        )
