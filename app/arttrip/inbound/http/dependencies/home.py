from typing import Annotated

from fastapi import Depends

from arttrip.application.port.input.home.use_cases import (
    ListGenreExhibitsUseCase,
    ListHomeArtistsUseCase,
    ListHomeExhibitHallsUseCase,
    ListTodayExhibitsUseCase,
)


def provide_list_today_exhibits_use_case() -> ListTodayExhibitsUseCase:
    raise NotImplementedError("composition root must override this dependency")


ListTodayExhibitsUseCaseDep = Annotated[
    ListTodayExhibitsUseCase, Depends(provide_list_today_exhibits_use_case)
]


def provide_list_genre_exhibits_use_case() -> ListGenreExhibitsUseCase:
    raise NotImplementedError("composition root must override this dependency")


ListGenreExhibitsUseCaseDep = Annotated[
    ListGenreExhibitsUseCase, Depends(provide_list_genre_exhibits_use_case)
]


def provide_list_home_exhibit_halls_use_case() -> ListHomeExhibitHallsUseCase:
    raise NotImplementedError("composition root must override this dependency")


ListHomeExhibitHallsUseCaseDep = Annotated[
    ListHomeExhibitHallsUseCase, Depends(provide_list_home_exhibit_halls_use_case)
]


def provide_list_home_artists_use_case() -> ListHomeArtistsUseCase:
    raise NotImplementedError("composition root must override this dependency")


ListHomeArtistsUseCaseDep = Annotated[
    ListHomeArtistsUseCase, Depends(provide_list_home_artists_use_case)
]
