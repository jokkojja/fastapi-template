from typing import Self

from repos.config import PostgreConfig
from repos.postgre import Postgre


class SomeService:
    def __init__(self, repo: Postgre) -> None:
        self._repo = repo

    @classmethod
    def from_env(cls) -> Self:
        config = PostgreConfig.from_env()
        return cls(Postgre(config=config))
