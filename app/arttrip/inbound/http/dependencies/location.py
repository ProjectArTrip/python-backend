from typing import Annotated

from fastapi import Depends

from arttrip.application.port.input.location.use_cases import (
    ListDomesticRegionsUseCase,
)


def provide_list_domestic_regions_use_case() -> ListDomesticRegionsUseCase:
    raise NotImplementedError("composition root must override this dependency")


ListDomesticRegionsUseCaseDep = Annotated[
    ListDomesticRegionsUseCase, Depends(provide_list_domestic_regions_use_case)
]
