from collections.abc import Sequence

from arttrip.application.domain.banner.banner import Banner
from arttrip.application.domain.banner.exceptions import BannerError


def arrange_banners(banners: Sequence[Banner], ordered_ids: Sequence[int]) -> None:
    banners_by_id = {banner.id: banner for banner in banners}
    if len(ordered_ids) != len(banners_by_id) or set(ordered_ids) != set(banners_by_id):
        raise BannerError.invalid_order()
    for display_order, banner_id in enumerate(ordered_ids):
        banners_by_id[banner_id].display_order = display_order
