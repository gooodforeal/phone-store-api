"""Базовый класс для репозиториев."""

from abc import ABC
from typing import Generic, TypeVar

from redis.asyncio import Redis

T = TypeVar("T")


class BaseRepository(ABC, Generic[T]):
    """Базовый класс для всех репозиториев."""

    def __init__(self, redis_client: Redis) -> None:
        """Инициализация репозитория с клиентом Redis."""
        self.redis_client = redis_client
