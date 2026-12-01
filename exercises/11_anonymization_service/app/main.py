import logging

from fastapi import FastAPI

from app.middleware.logging import RequestLoggingMiddleware
from app.routes import health

logging.basicConfig(level=logging.INFO)


def create_app() -> FastAPI:
    app = FastAPI(title="Anonymization Service", version="1.0.0")

    app.add_middleware(RequestLoggingMiddleware)

    app.include_router(health.router)
    return app


app = create_app()
