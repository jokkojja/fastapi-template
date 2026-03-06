from fastapi import Depends, FastAPI

from api.rest.app import app
from app_globals import AppGlobals


def get_app() -> FastAPI:
    return app


def get_app_globals(app: FastAPI = Depends(get_app)) -> AppGlobals:
    return app.state.globals
