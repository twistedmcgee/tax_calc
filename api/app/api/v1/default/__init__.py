
from fastapi import APIRouter
from .default import add_routes_to_router

router = APIRouter(tags=["Query defaults"])

add_routes_to_router(router=router)
