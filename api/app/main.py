from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.routing import APIRouter
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.core import settings
from app.api import router

def create_application(router: APIRouter, **kwargs: any) -> FastAPI:
    kwargs.update({
        "title": settings.APP_NAME
    })
    application = FastAPI(**kwargs)
    application.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"]
    )
    application.include_router(router)
    application.mount("/web", StaticFiles(directory="../static", html=True), name="static")
    application.add_route("/", RedirectResponse(url="/web"), ["GET"])
    return application

app = create_application(router = router)