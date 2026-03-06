from dataclasses import dataclass
from typing import Self

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from repos.config import PostgreConfig


@dataclass(frozen=True)
class AppGlobals:
    session_factory: async_sessionmaker[AsyncSession]

    @classmethod
    async def create(cls) -> Self:
        config = PostgreConfig.from_env()
        engine = create_async_engine(config.async_dsn)
        factory = async_sessionmaker(engine, expire_on_commit=False)
        return cls(session_factory=factory)
