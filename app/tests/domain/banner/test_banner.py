from datetime import UTC, datetime

import pytest
from arttrip.application.domain.banner.banner import Banner
from arttrip.application.domain.banner.banner_type import BannerType
from arttrip.application.domain.banner.exceptions import BannerError
from arttrip.application.util.exception import DomainException

VISIBLE_FROM = datetime(2026, 12, 1, tzinfo=UTC)
VISIBLE_TO = datetime(2026, 12, 31, tzinfo=UTC)


def create_banner(
    *,
    title: str = "겨울 기획전",
    visible_from: datetime = VISIBLE_FROM,
    visible_to: datetime = VISIBLE_TO,
) -> Banner:
    return Banner.create(
        title=title,
        image_key="banners/sample.jpg",
        exhibit_id=1,
        display_order=0,
        active=True,
        visible_from=visible_from,
        visible_to=visible_to,
        created_by=1,
    )


class TestBanner:
    def test_노출_시작과_종료가_같으면_만들_수_없다(self) -> None:
        # given
        same_moment = VISIBLE_FROM

        # when
        with pytest.raises(DomainException) as raised:
            create_banner(visible_from=same_moment, visible_to=same_moment)

        # then
        assert raised.value.code == "BANNER_PERIOD_INVALID"

    def test_시간대_없는_시각으로는_만들_수_없다(self) -> None:
        # given
        naive_from = datetime(2026, 12, 1)

        # when
        with pytest.raises(DomainException) as raised:
            create_banner(visible_from=naive_from)

        # then
        assert raised.value.code == "DATETIME_NAIVE"

    def test_공백뿐인_이름으로는_만들_수_없다(self) -> None:
        # given
        blank_title = "   "

        # when
        with pytest.raises(DomainException) as raised:
            create_banner(title=blank_title)

        # then
        assert raised.value.code == "BANNER_TITLE_REQUIRED"

    def test_고정_배너는_수정할_수_없다(self) -> None:
        # given
        banner = Banner(
            id_=1,
            title="작가 등록하기",
            image_key=None,
            exhibit_id=None,
            display_order=0,
            active=True,
            banner_type=BannerType.ARTIST_REGISTER,
            visible_from=None,
            visible_to=None,
            created_by=None,
        )

        # when
        with pytest.raises(BannerError) as error:
            banner.revise(
                title="다른 이름",
                exhibit_id=1,
                display_order=5,
                active=False,
                visible_from=datetime(2026, 12, 1, tzinfo=UTC),
                visible_to=datetime(2026, 12, 31, tzinfo=UTC),
            )

        # then
        assert error.value.code == "BANNER_FIXED_NOT_EDITABLE"
        assert banner.title == "작가 등록하기"
        assert banner.active is True
