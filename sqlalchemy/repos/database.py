from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from repos.config import PostgreConfig


def create_session_factory(config: PostgreConfig) -> async_sessionmaker[AsyncSession]:
    engine = create_async_engine(config.async_dsn)
    return async_sessionmaker(engine, expire_on_commit=False)
