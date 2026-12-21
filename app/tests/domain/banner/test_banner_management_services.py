from datetime import UTC, datetime
from types import TracebackType
from typing import Self
from unittest.mock import Mock

import pytest
from arttrip.application.domain.banner.banner import Banner
from arttrip.application.domain.banner.banner_management_services import (
    CreateBannerService,
    UpdateBannerService,
)
from arttrip.application.domain.image.stored_images import UploadedImage
from arttrip.application.port.input.banner.commands import (
    CreateBannerCommand,
    UpdateBannerCommand,
)
from arttrip.application.port.output.banner_port import BannerPort
from arttrip.application.port.output.exhibit_port import ExhibitPort
from arttrip.application.port.output.image_storage_port import ImageStoragePort
from arttrip.application.port.output.unit_of_work import UnitOfWork


class CommitFailedError(Exception):
    pass


class InMemoryImageStorage(ImageStoragePort):
    def __init__(self) -> None:
        self.uploaded_keys: list[str] = []
        self.objects: dict[str, bytes] = {}

    def upload(self, *, key: str, content: bytes, content_type: str) -> None:
        self.uploaded_keys.append(key)
        self.objects[key] = content

    def delete(self, key: str) -> None:
        del self.objects[key]

    def public_url(self, key: str) -> str:
        return key


class CommitFailingUnitOfWork(UnitOfWork):
    def __init__(self) -> None:
        self.exhibits = Mock(spec=ExhibitPort)
        self.banners = Mock(spec=BannerPort)

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        if exc_type is None:
            raise CommitFailedError


class TestCreateBannerService:
    def test_커밋이_실패하면_올린_이미지를_남기지_않는다(self) -> None:
        # given
        storage = InMemoryImageStorage()
        service = CreateBannerService(uow=CommitFailingUnitOfWork(), storage=storage)
        command = CreateBannerCommand(
            admin_id=1,
            title="겨울 기획전",
            image=UploadedImage(
                content=b"image", content_type="image/jpeg", extension="jpg"
            ),
            exhibit_id=1,
            display_order=0,
            active=True,
            visible_from=datetime(2026, 12, 1, tzinfo=UTC),
            visible_to=datetime(2026, 12, 31, tzinfo=UTC),
        )

        # when
        with pytest.raises(CommitFailedError):
            service.create_banner(command)

        # then
        assert len(storage.uploaded_keys) == 1
        assert storage.objects == {}

    def test_커밋이_실패하면_새_이미지는_지우고_기존_이미지는_남긴다(self) -> None:
        # given
        storage = InMemoryImageStorage()
        storage.objects["banners/old.jpg"] = b"old"
        banners = Mock(spec=BannerPort)
        banners.find_by_id_for_update.return_value = Banner.create(
            title="겨울 기획전",
            image_key="banners/old.jpg",
            exhibit_id=1,
            display_order=0,
            active=True,
            visible_from=datetime(2026, 12, 1, tzinfo=UTC),
            visible_to=datetime(2026, 12, 31, tzinfo=UTC),
            created_by=1,
        )
        uow = CommitFailingUnitOfWork()
        uow.banners = banners
        service = UpdateBannerService(uow=uow, storage=storage)
        command = UpdateBannerCommand(
            banner_id=1,
            title="봄 기획전",
            image=UploadedImage(
                content=b"new", content_type="image/jpeg", extension="jpg"
            ),
            exhibit_id=1,
            display_order=0,
            active=True,
            visible_from=datetime(2026, 12, 1, tzinfo=UTC),
            visible_to=datetime(2026, 12, 31, tzinfo=UTC),
        )

        # when
        with pytest.raises(CommitFailedError):
            service.update_banner(command)

        # then
        assert storage.objects == {"banners/old.jpg": b"old"}
