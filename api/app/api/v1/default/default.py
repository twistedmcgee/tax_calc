from enum import Enum
from app import schemas
from app.core import settings
from fastapi import APIRouter

def get_default():
    def endpoint() -> schemas.DefaultsSchema:

        return {
            "annual_expenses": settings.ANNUAL_EXPENSES,
            "tax_buffer": settings.TAX_BUFFER,
            "super_rate": settings.SUPER_RATE
        }
    return endpoint

def add_routes_to_router(router: APIRouter, tags: list[str | Enum] | None = None):
    router.add_api_route(
        "",
        get_default(),
        methods=["GET"],
        tags=tags,
        description = "Query defaults",
        operation_id = "get_default",
        summary = "Query defaults",
    )