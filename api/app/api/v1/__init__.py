from fastapi import APIRouter
from .calc import router as calc_router
from .default import router as default_router

router = APIRouter(prefix="/v1")

router.include_router(calc_router, prefix="/calc")
router.include_router(default_router, prefix="/default")
