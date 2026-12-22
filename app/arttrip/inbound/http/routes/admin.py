from fastapi import APIRouter, Depends

from arttrip.inbound.http.dependencies.auth import require_admin
from arttrip.inbound.http.routes import (
    admin_artist_applications,
    admin_banners,
    admin_curations,
    admin_exhibit_imports,
    admin_exhibits,
    admin_pushes,
)

admin_router = APIRouter(prefix="/admin", dependencies=[Depends(require_admin)])
admin_router.include_router(
    admin_artist_applications.router,
    prefix="/artistRequests",
    tags=["adminArtistRequests"],
    include_in_schema=False,
)
admin_router.include_router(
    admin_exhibit_imports.router,
    prefix="/exhibits",
    tags=["adminExhibits"],
    include_in_schema=False,
)
admin_router.include_router(
    admin_exhibits.router,
    prefix="/exhibits",
    tags=["adminExhibits"],
    include_in_schema=False,
)

admin_router.include_router(
    admin_curations.router,
    prefix="/curations",
    tags=["adminCurations"],
    include_in_schema=False,
)
admin_router.include_router(
    admin_pushes.router,
    prefix="/push",
    tags=["pushTest"],
    include_in_schema=False,
)
admin_router.include_router(
    admin_banners.router,
    prefix="/banners",
    tags=["adminBanners"],
)
