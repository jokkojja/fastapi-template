from fastapi import APIRouter

from api.schemas.model import Model

router = APIRouter(prefix="/example", tags=["example"])


@router.get("/")
async def example() -> Model:
    return Model(status="ok")
