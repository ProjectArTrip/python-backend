from typing import Annotated

from fastapi import Depends

from arttrip.application.port.input.exhibit_hall.use_cases import (
    SearchExhibitHallsUseCase,
)


def provide_search_exhibit_halls_use_case() -> SearchExhibitHallsUseCase:
    raise NotImplementedError("composition root must override this dependency")


SearchExhibitHallsUseCaseDep = Annotated[
    SearchExhibitHallsUseCase, Depends(provide_search_exhibit_halls_use_case)
]
