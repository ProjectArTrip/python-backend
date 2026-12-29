from typing import Annotated

from fastapi import Depends

from arttrip.application.port.input.location.use_cases import ListSidosUseCase


def provide_list_sidos_use_case() -> ListSidosUseCase:
    raise NotImplementedError("composition root must override this dependency")


ListSidosUseCaseDep = Annotated[ListSidosUseCase, Depends(provide_list_sidos_use_case)]
