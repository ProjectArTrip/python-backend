from dataclasses import dataclass


@dataclass(frozen=True)
class SidoView:
    name: str
    image_url: str | None
