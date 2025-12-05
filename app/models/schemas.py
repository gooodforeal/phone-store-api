"""Pydantic схемы для валидации запросов и ответов."""

from pydantic import BaseModel, Field, field_validator

from app.utils.validators import validate_phone_number


class PhoneAddressCreate(BaseModel):
    """Схема для создания новой связки телефон-адрес."""

    phone: str = Field(..., description="Номер телефона", min_length=1)
    address: str = Field(..., description="Адрес", min_length=10)

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v: str) -> str:
        """
        Валидация номера телефона.

        Args:
            v: Номер телефона для валидации

        Returns:
            Валидированный номер телефона

        Raises:
            ValueError: Если номер телефона не соответствует формату
        """
        return validate_phone_number(v)


class PhoneAddressUpdate(BaseModel):
    """Схема для обновления адреса."""

    address: str = Field(..., description="Новый адрес", min_length=10)


class PhoneAddressResponse(BaseModel):
    """Схема ответа с адресом телефона."""

    phone: str = Field(..., description="Номер телефона")
    address: str = Field(..., description="Адрес")

    model_config = {
        "json_schema_extra": {
            "example": {"phone": "+79991234567", "address": "Москва, ул. Ленина, д. 1"}
        }
    }
