import pytest
from arttrip.application.port.input.pagination import PageRequest


class TestPageRequest:
    # 막는 실패: HTTP 검증을 거치지 않는 호출이 음수 offset 이나 0건 조회를 DB 로 보내는 것
    @pytest.mark.parametrize(
        ("page", "size"),
        [(-1, 20), (0, 0), (0, -1)],
        ids=["음수 page", "size 0", "음수 size"],
    )
    def test_범위를_벗어난_페이지_요청은_만들어지지_않는다(
        self, page: int, size: int
    ) -> None:
        # when, then
        with pytest.raises(ValueError):
            PageRequest(page=page, size=size)
