from typing import Annotated

from fastapi import APIRouter, Query

from arttrip.application.domain.image.exceptions import ImageError
from arttrip.application.port.input.home.queries import (
    ListGenreExhibitsQuery,
    ListTodayExhibitsQuery,
)
from arttrip.inbound.http.dependencies.auth import OptionalUserDep
from arttrip.inbound.http.dependencies.banner import ListHomeBannersUseCaseDep
from arttrip.inbound.http.dependencies.home import (
    ListGenreExhibitsUseCaseDep,
    ListHomeExhibitHallsUseCaseDep,
    ListTodayExhibitsUseCaseDep,
)
from arttrip.inbound.http.openapi import AUTHENTICATION_ERRORS, error_responses
from arttrip.inbound.http.routes.exhibits import to_exhibit_summary_response
from arttrip.inbound.http.schemas.home import (
    HomeBannerListResponse,
    HomeBannerResponse,
    HomeExhibitHallListResponse,
    HomeExhibitHallResponse,
    HomeExhibitListResponse,
    HomeGenreParams,
)

router = APIRouter()


@router.get(
    "/exhibits/today",
    response_model=HomeExhibitListResponse,
    responses=error_responses(*AUTHENTICATION_ERRORS),
)
def list_today_exhibits(
    current_user: OptionalUserDep,
    use_case: ListTodayExhibitsUseCaseDep,
) -> HomeExhibitListResponse:

    exhibits = use_case.list_today_exhibits(
        ListTodayExhibitsQuery(
            user_id=current_user.user_id if current_user is not None else None,
        )
    )

    return HomeExhibitListResponse(
        exhibits=[to_exhibit_summary_response(exhibit) for exhibit in exhibits]
    )


@router.get(
    "/exhibits/genres",
    response_model=HomeExhibitListResponse,
    responses=error_responses(*AUTHENTICATION_ERRORS),
)
def list_genre_exhibits(
    current_user: OptionalUserDep,
    use_case: ListGenreExhibitsUseCaseDep,
    params: Annotated[HomeGenreParams, Query()],
) -> HomeExhibitListResponse:
    exhibits = use_case.list_genre_exhibits(
        ListGenreExhibitsQuery(
            user_id=current_user.user_id if current_user is not None else None,
            genre_id=params.genre_id,
        )
    )
    return HomeExhibitListResponse(
        exhibits=[to_exhibit_summary_response(exhibit) for exhibit in exhibits]
    )


@router.get(
    "/exhibitHalls",
    response_model=HomeExhibitHallListResponse,
    responses=error_responses(ImageError.storage_unavailable),
)
def list_home_exhibit_halls(
    use_case: ListHomeExhibitHallsUseCaseDep,
) -> HomeExhibitHallListResponse:
    exhibit_halls = use_case.list_home_exhibit_halls()
    return HomeExhibitHallListResponse(
        exhibit_halls=[
            HomeExhibitHallResponse(
                exhibit_hall_id=exhibit_hall.exhibit_hall_id,
                name=exhibit_hall.name,
                region=exhibit_hall.region,
                latitude=float(exhibit_hall.latitude),
                longitude=float(exhibit_hall.longitude),
                ongoing_exhibit_count=exhibit_hall.ongoing_exhibit_count,
                image_url=exhibit_hall.image_url,
                hall_type=exhibit_hall.hall_type,
            )
            for exhibit_hall in exhibit_halls
        ]
    )


@router.get(
    "/banners",
    response_model=HomeBannerListResponse,
    responses=error_responses(ImageError.storage_unavailable),
)
def list_home_banners(use_case: ListHomeBannersUseCaseDep) -> HomeBannerListResponse:
    return HomeBannerListResponse(
        banners=[
            HomeBannerResponse(
                banner_id=banner.banner_id,
                title=banner.title,
                subtitle=banner.subtitle,
                button_label=banner.button_label,
                action=banner.action,
                image_url=banner.image_url,
                exhibit_id=banner.exhibit_id,
            )
            for banner in use_case.list_home_banners()
        ]
    )
