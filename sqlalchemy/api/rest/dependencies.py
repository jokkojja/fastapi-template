from typing import AsyncIterator

from fastapi import Depends, FastAPI
from sqlalchemy.ext.asyncio import AsyncSession

from api.rest.app import app
from app_globals import AppGlobals


def get_app() -> FastAPI:
    return app


def get_app_globals(app: FastAPI = Depends(get_app)) -> AppGlobals:
    return app.state.globals


async def get_session(
    globals: AppGlobals = Depends(get_app_globals),
) -> AsyncIterator[AsyncSession]:
    async with globals.session_factory() as session:
        yield session
