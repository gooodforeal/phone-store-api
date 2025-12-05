"""Базовый класс для сервисов."""

from abc import ABC
from typing import Generic, TypeVar

TRepository = TypeVar("TRepository")


class BaseService(ABC, Generic[TRepository]):
    """Базовый класс для всех сервисов."""

    def __init__(self, repository: TRepository) -> None:
        """Инициализация сервиса с репозиторием."""
        self.repository = repository
