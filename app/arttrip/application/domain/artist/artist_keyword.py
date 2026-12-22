class ArtistKeyword:
    def __init__(self, *, id_: int | None, keyword_id: int) -> None:
        self._id = id_
        self.keyword_id = keyword_id

    @property
    def id(self) -> int | None:
        return self._id
