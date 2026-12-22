from typing import Annotated

from fastapi import APIRouter, Form, Path, Query, UploadFile

from arttrip.application.domain.banner.exceptions import BannerError
from arttrip.application.domain.exhibit.exceptions import ExhibitError
from arttrip.application.domain.image.exceptions import ImageError
from arttrip.application.domain.image.stored_images import UploadedImage
from arttrip.application.port.input.banner.commands import (
    ChangeBannerActiveCommand,
    CreateBannerCommand,
    ReorderBannersCommand,
    UpdateBannerCommand,
)
from arttrip.application.port.input.pagination import PageRequest
from arttrip.common import settings
from arttrip.inbound.http.dependencies.auth import AdminUserDep
from arttrip.inbound.http.dependencies.banner import (
    ChangeBannerActiveUseCaseDep,
    CreateBannerUseCaseDep,
    DeleteBannerUseCaseDep,
    ListBannersUseCaseDep,
    ReorderBannersUseCaseDep,
    UpdateBannerUseCaseDep,
)
from arttrip.inbound.http.image_upload import read_image_upload
from arttrip.inbound.http.openapi import ADMIN_ERRORS, error_responses
from arttrip.inbound.http.schemas.admin_banners import (
    AdminBannerCreatedResponse,
    AdminBannerListItemResponse,
    BannerCreateRequest,
    ChangeBannerActiveRequest,
    ReorderBannersRequest,
)
from arttrip.inbound.http.schemas.base import AdminPageParams, PageResponse

router = APIRouter()

CreateForm = Annotated[BannerCreateRequest, Form()]
BannerIdParam = Annotated[int, Path(gt=0)]


@router.get(
    "",
    response_model=PageResponse[AdminBannerListItemResponse],
    responses=error_responses(*ADMIN_ERRORS),
)
def list_banners(
    use_case: ListBannersUseCaseDep,
    params: Annotated[AdminPageParams, Query()],
) -> PageResponse[AdminBannerListItemResponse]:
    result = use_case.list_banners(PageRequest(page=params.page, size=params.size))
    return PageResponse[AdminBannerListItemResponse].of(
        result,
        items=[
            AdminBannerListItemResponse(
                banner_id=item.banner_id,
                title=item.title,
                image_url=item.image_url,
                exhibit_id=item.exhibit_id,
                display_order=item.display_order,
                active=item.active,
                banner_type=item.banner_type,
                visible_from=item.visible_from,
                visible_to=item.visible_to,
                status=item.status,
            )
            for item in result.items
        ],
    )


@router.post(
    "",
    status_code=201,
    response_model=AdminBannerCreatedResponse,
    responses=error_responses(
        *ADMIN_ERRORS,
        BannerError.title_required,
        BannerError.invalid_period,
        ExhibitError.not_found,
        ImageError.storage_unavailable,
    ),
)
def create_banner(
    body: CreateForm,
    admin: AdminUserDep,
    use_case: CreateBannerUseCaseDep,
) -> AdminBannerCreatedResponse:
    banner_id = use_case.create_banner(
        CreateBannerCommand(
            admin_id=admin.user_id,
            title=body.title,
            image=_read_image(body.image),
            exhibit_id=body.exhibit_id,
            display_order=body.display_order,
            active=body.active,
            visible_from=body.visible_from,
            visible_to=body.visible_to,
        )
    )
    return AdminBannerCreatedResponse(banner_id=banner_id)


@router.put(
    "/order",
    status_code=204,
    responses=error_responses(*ADMIN_ERRORS, BannerError.invalid_order),
)
def reorder_banners(
    body: ReorderBannersRequest,
    use_case: ReorderBannersUseCaseDep,
) -> None:
    use_case.reorder_banners(ReorderBannersCommand(banner_ids=tuple(body.banner_ids)))


@router.put(
    "/{banner_id}",
    status_code=204,
    responses=error_responses(
        *ADMIN_ERRORS,
        BannerError.not_found,
        BannerError.title_required,
        BannerError.invalid_period,
        ExhibitError.not_found,
        ImageError.storage_unavailable,
        BannerError.fixed_not_editable,
    ),
)
def update_banner(
    banner_id: BannerIdParam,
    body: CreateForm,
    use_case: UpdateBannerUseCaseDep,
) -> None:
    use_case.update_banner(
        UpdateBannerCommand(
            banner_id=banner_id,
            title=body.title,
            image=_read_image(body.image),
            exhibit_id=body.exhibit_id,
            display_order=body.display_order,
            active=body.active,
            visible_from=body.visible_from,
            visible_to=body.visible_to,
        )
    )


@router.delete(
    "/{banner_id}",
    status_code=204,
    responses=error_responses(
        *ADMIN_ERRORS,
        BannerError.not_found,
        BannerError.fixed_not_editable,
    ),
)
def delete_banner(
    banner_id: BannerIdParam,
    use_case: DeleteBannerUseCaseDep,
) -> None:
    use_case.delete_banner(banner_id)


@router.patch(
    "/{banner_id}/active",
    status_code=204,
    responses=error_responses(*ADMIN_ERRORS, BannerError.not_found),
)
def change_banner_active(
    banner_id: BannerIdParam,
    body: ChangeBannerActiveRequest,
    use_case: ChangeBannerActiveUseCaseDep,
) -> None:
    use_case.change_banner_active(
        ChangeBannerActiveCommand(banner_id=banner_id, active=body.active)
    )


def _read_image(file: UploadFile) -> UploadedImage:
    limits = settings.image
    prepared = read_image_upload(
        file,
        max_bytes=limits.max_bytes,
        max_pixels=limits.max_pixels,
        max_side=limits.max_side,
        quality=limits.jpeg_quality,
    )
    return UploadedImage(
        content=prepared.content,
        content_type=prepared.content_type,
        extension=prepared.extension,
    )
