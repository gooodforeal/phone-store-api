"""Точка входа в приложение."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes.phones import router as phones_router
from app.core.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Управление жизненным циклом приложения."""
    # Startup
    yield
    # Shutdown


app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description="Микросервис для хранения и управления связками телефон-адрес",
    lifespan=lifespan,
)

app.include_router(phones_router)


@app.get("/", tags=["health"])
async def root() -> dict[str, str]:
    """Проверка работоспособности API."""
    return {"message": "Phone Store API is running"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
