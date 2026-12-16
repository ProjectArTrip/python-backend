from fastapi import Request

from arttrip.application.domain.banner.banner_management_services import (
    ChangeBannerActiveService,
    CreateBannerService,
    DeleteBannerService,
    ListBannersService,
    ReorderBannersService,
    UpdateBannerService,
)
from arttrip.application.domain.banner.banner_services import ListHomeBannersService
from arttrip.application.port.input.banner.use_cases import (
    ChangeBannerActiveUseCase,
    CreateBannerUseCase,
    DeleteBannerUseCase,
    ListBannersUseCase,
    ListHomeBannersUseCase,
    ReorderBannersUseCase,
    UpdateBannerUseCase,
)
from arttrip.bootstrap.wiring.common import Overrides, new_unit_of_work
from arttrip.inbound.http.dependencies.banner import (
    provide_change_banner_active_use_case,
    provide_create_banner_use_case,
    provide_delete_banner_use_case,
    provide_list_banners_use_case,
    provide_list_home_banners_use_case,
    provide_reorder_banners_use_case,
    provide_update_banner_use_case,
)


def build_create_banner_use_case(request: Request) -> CreateBannerUseCase:
    return CreateBannerService(
        uow=new_unit_of_work(request), storage=request.app.state.image_storage
    )


def build_list_banners_use_case(request: Request) -> ListBannersUseCase:
    return ListBannersService(
        uow=new_unit_of_work(request), storage=request.app.state.image_storage
    )


def build_delete_banner_use_case(request: Request) -> DeleteBannerUseCase:
    return DeleteBannerService(
        uow=new_unit_of_work(request), storage=request.app.state.image_storage
    )


def build_update_banner_use_case(request: Request) -> UpdateBannerUseCase:
    return UpdateBannerService(
        uow=new_unit_of_work(request), storage=request.app.state.image_storage
    )


def build_change_banner_active_use_case(request: Request) -> ChangeBannerActiveUseCase:
    return ChangeBannerActiveService(uow=new_unit_of_work(request))


def build_reorder_banners_use_case(request: Request) -> ReorderBannersUseCase:
    return ReorderBannersService(uow=new_unit_of_work(request))


def build_list_home_banners_use_case(request: Request) -> ListHomeBannersUseCase:
    return ListHomeBannersService(
        uow=new_unit_of_work(request), storage=request.app.state.image_storage
    )


def wire_banner(overrides: Overrides) -> None:
    overrides[provide_create_banner_use_case] = build_create_banner_use_case
    overrides[provide_list_banners_use_case] = build_list_banners_use_case
    overrides[provide_delete_banner_use_case] = build_delete_banner_use_case
    overrides[provide_update_banner_use_case] = build_update_banner_use_case
    overrides[provide_change_banner_active_use_case] = (
        build_change_banner_active_use_case
    )
    overrides[provide_reorder_banners_use_case] = build_reorder_banners_use_case
    overrides[provide_list_home_banners_use_case] = build_list_home_banners_use_case
