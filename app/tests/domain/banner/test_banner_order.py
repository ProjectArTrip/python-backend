import pytest
from arttrip.application.domain.banner.banner import Banner
from arttrip.application.domain.banner.banner_order import arrange_banners
from arttrip.application.domain.banner.banner_type import BannerType
from arttrip.application.domain.banner.exceptions import BannerError


def fixed_banner(banner_id: int, display_order: int) -> Banner:
    return Banner(
        id_=banner_id,
        title="작가 등록하기",
        image_key=None,
        exhibit_id=None,
        display_order=display_order,
        active=True,
        banner_type=BannerType.ARTIST_REGISTER,
        visible_from=None,
        visible_to=None,
        created_by=None,
    )


class TestArrangeBanners:
    @pytest.mark.parametrize(
        "ordered_ids",
        [[1], [1, 1], [1, 3], [1, 2, 3]],
        ids=["빠진 배너", "중복 id", "없는 id", "남는 id"],
    )
    def test_모든_배너를_한_번씩_담지_않으면_순서를_바꾸지_않는다(
        self, ordered_ids: list[int]
    ) -> None:
        # given
        banners = [fixed_banner(1, 0), fixed_banner(2, 1)]

        # when
        with pytest.raises(BannerError) as raised:
            arrange_banners(banners, ordered_ids)

        # then
        assert raised.value.code == "BANNER_ORDER_INVALID"
        assert [banner.display_order for banner in banners] == [0, 1]
