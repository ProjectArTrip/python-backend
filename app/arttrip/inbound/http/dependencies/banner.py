from typing import Annotated

from fastapi import Depends

from arttrip.application.port.input.banner.use_cases import (
    ChangeBannerActiveUseCase,
    CreateBannerUseCase,
    DeleteBannerUseCase,
    ListBannersUseCase,
    ListHomeBannersUseCase,
    ReorderBannersUseCase,
    UpdateBannerUseCase,
)


def provide_create_banner_use_case() -> CreateBannerUseCase:
    raise NotImplementedError("composition root must override this dependency")


def provide_list_banners_use_case() -> ListBannersUseCase:
    raise NotImplementedError("composition root must override this dependency")


def provide_update_banner_use_case() -> UpdateBannerUseCase:
    raise NotImplementedError("composition root must override this dependency")


def provide_delete_banner_use_case() -> DeleteBannerUseCase:
    raise NotImplementedError("composition root must override this dependency")


def provide_change_banner_active_use_case() -> ChangeBannerActiveUseCase:
    raise NotImplementedError("composition root must override this dependency")


def provide_reorder_banners_use_case() -> ReorderBannersUseCase:
    raise NotImplementedError("composition root must override this dependency")


def provide_list_home_banners_use_case() -> ListHomeBannersUseCase:
    raise NotImplementedError("composition root must override this dependency")


ChangeBannerActiveUseCaseDep = Annotated[
    ChangeBannerActiveUseCase, Depends(provide_change_banner_active_use_case)
]

CreateBannerUseCaseDep = Annotated[
    CreateBannerUseCase, Depends(provide_create_banner_use_case)
]

ListBannersUseCaseDep = Annotated[
    ListBannersUseCase, Depends(provide_list_banners_use_case)
]

UpdateBannerUseCaseDep = Annotated[
    UpdateBannerUseCase, Depends(provide_update_banner_use_case)
]

DeleteBannerUseCaseDep = Annotated[
    DeleteBannerUseCase, Depends(provide_delete_banner_use_case)
]

ReorderBannersUseCaseDep = Annotated[
    ReorderBannersUseCase, Depends(provide_reorder_banners_use_case)
]

ListHomeBannersUseCaseDep = Annotated[
    ListHomeBannersUseCase, Depends(provide_list_home_banners_use_case)
]
