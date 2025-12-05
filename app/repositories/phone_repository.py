"""Репозиторий для работы с телефонами в Redis."""

from typing import Optional


from app.repositories.base_repository import BaseRepository


class PhoneRepository(BaseRepository[str]):
    """Репозиторий для управления данными телефонов в Redis."""

    async def get_address(self, phone: str) -> Optional[str]:
        """
        Получить адрес по номеру телефона.

        Args:
            phone: Номер телефона

        Returns:
            Адрес или None, если телефон не найден
        """
        address = await self.redis_client.get(phone)
        return address

    async def create_phone_address(self, phone: str, address: str) -> bool:
        """
        Создать новую связку телефон-адрес.

        Args:
            phone: Номер телефона
            address: Адрес

        Returns:
            True, если создано успешно, False если уже существует
        """
        result = await self.redis_client.set(phone, address, nx=True)
        return result is True

    async def update_phone_address(self, phone: str, address: str) -> bool:
        """
        Обновить адрес для существующего телефона.

        Args:
            phone: Номер телефона
            address: Новый адрес

        Returns:
            True, если обновлено успешно, False если телефон не найден
        """
        result = await self.redis_client.set(phone, address, xx=True)
        return result is True

    async def delete_phone(self, phone: str) -> bool:
        """
        Удалить запись телефона.

        Args:
            phone: Номер телефона

        Returns:
            True, если удалено успешно, False если телефон не найден
        """
        result = await self.redis_client.delete(phone)
        return result > 0

    async def exists(self, phone: str) -> bool:
        """
        Проверить существование телефона в базе.

        Args:
            phone: Номер телефона

        Returns:
            True, если телефон существует
        """
        result = await self.redis_client.exists(phone)
        return result > 0
