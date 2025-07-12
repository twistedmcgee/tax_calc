
from fastapi import APIRouter
from .calc import add_routes_to_router

router = APIRouter(tags=["Do calculation"])

add_routes_to_router(router=router)
