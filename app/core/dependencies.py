"""Dependency injection для слоев приложения."""

from typing import Annotated

from fastapi import Depends
from redis.asyncio import Redis

from app.core.config import settings
from app.repositories.phone_repository import PhoneRepository
from app.services.phone_service import PhoneService


async def get_redis_client() -> Redis:
    """Создает и возвращает клиент Redis."""
    redis_client = Redis(
        host=settings.redis_host,
        port=settings.redis_port,
        db=settings.redis_db,
        password=settings.redis_password,
        decode_responses=True,
    )
    try:
        yield redis_client
    finally:
        await redis_client.aclose()


async def get_phone_repository(
    redis: Annotated[Redis, Depends(get_redis_client)],
) -> PhoneRepository:
    """Возвращает экземпляр репозитория телефонов."""
    return PhoneRepository(redis_client=redis)


async def get_phone_service(
    repository: Annotated[PhoneRepository, Depends(get_phone_repository)],
) -> PhoneService:
    """Возвращает экземпляр сервиса телефонов."""
    return PhoneService(repository=repository)


PhoneServiceDependency = Annotated[PhoneService, Depends(get_phone_service)]
PhoneRepositoryDependency = Annotated[PhoneRepository, Depends(get_phone_repository)]
RedisClientDependency = Annotated[Redis, Depends(get_redis_client)]
