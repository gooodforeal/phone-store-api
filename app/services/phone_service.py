"""Сервис для бизнес-логики работы с телефонами."""

from app.core.exceptions import PhoneAlreadyExistsError, PhoneNotFoundError
from app.models.schemas import PhoneAddressResponse
from app.repositories.phone_repository import PhoneRepository
from app.services.base_service import BaseService


class PhoneService(BaseService[PhoneRepository]):
    """Сервис для управления связками телефон-адрес."""

    async def get_address_by_phone(self, phone: str) -> PhoneAddressResponse:
        """
        Получить адрес по номеру телефона.

        Args:
            phone: Номер телефона

        Returns:
            PhoneAddressResponse с адресом

        Raises:
            PhoneNotFoundError: Если телефон не найден
        """
        address = await self.repository.get_address(phone)
        if address is None:
            raise PhoneNotFoundError(phone)
        return PhoneAddressResponse(phone=phone, address=address)

    async def create_phone_address(
        self, phone: str, address: str
    ) -> PhoneAddressResponse:
        """
        Создать новую связку телефон-адрес.

        Args:
            phone: Номер телефона
            address: Адрес

        Returns:
            PhoneAddressResponse с созданной связкой

        Raises:
            PhoneAlreadyExistsError: Если телефон уже существует
        """
        created = await self.repository.create_phone_address(phone, address)
        if not created:
            raise PhoneAlreadyExistsError(phone)
        return PhoneAddressResponse(phone=phone, address=address)

    async def update_phone_address(
        self, phone: str, address: str
    ) -> PhoneAddressResponse:
        """
        Обновить адрес для существующего телефона.

        Args:
            phone: Номер телефона
            address: Новый адрес

        Returns:
            PhoneAddressResponse с обновленным адресом

        Raises:
            PhoneNotFoundError: Если телефон не найден
        """
        updated = await self.repository.update_phone_address(phone, address)
        if not updated:
            raise PhoneNotFoundError(phone)
        return PhoneAddressResponse(phone=phone, address=address)

    async def delete_phone(self, phone: str) -> None:
        """
        Удалить запись телефона.

        Args:
            phone: Номер телефона

        Raises:
            PhoneNotFoundError: Если телефон не найден
        """
        deleted = await self.repository.delete_phone(phone)
        if not deleted:
            raise PhoneNotFoundError(phone)
