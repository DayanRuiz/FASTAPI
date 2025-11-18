from fastapi import APIRouter
from .usuarios import router as usuarios_router
from .transportistas import router as transportistas_router

api_router = APIRouter()

api_router.include_router(usuarios_router, prefix="/usuarios", tags=["Usuarios"])
api_router.include_router(transportistas_router, prefix="/transportistas", tags=["Transportistas"])

