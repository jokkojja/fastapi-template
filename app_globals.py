from dataclasses import dataclass
from typing import Any, Self


@dataclass(frozen=True)
class AppGlobals:
    some_global: Any

    @classmethod
    async def create(cls) -> Self:
        return cls("any")
