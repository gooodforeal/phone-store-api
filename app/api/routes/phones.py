"""API роуты для работы с телефонами."""

from fastapi import APIRouter, HTTPException, status

from app.core.dependencies import PhoneServiceDependency
from app.core.exceptions import (
    PhoneAlreadyExistsError,
    PhoneNotFoundError,
)
from app.models.schemas import (
    PhoneAddressCreate,
    PhoneAddressResponse,
    PhoneAddressUpdate,
)

router = APIRouter(prefix="/phones", tags=["phones"])


@router.get(
    "/{phone}",
    response_model=PhoneAddressResponse,
    status_code=status.HTTP_200_OK,
    summary="Получить адрес по номеру телефона",
    description="Возвращает адрес, связанный с указанным номером телефона. "
    "Данные извлекаются из Redis по ключу phone.",
)
async def get_phone_address(
    phone: str,
    service: PhoneServiceDependency,
) -> PhoneAddressResponse:
    """
    Получить сохранённый адрес по номеру телефона.

    Используется для быстрой проверки наличия данных и извлечения адреса клиента.

    Args:
        phone: Номер телефона
        service: Сервис для работы с телефонами

    Returns:
        PhoneAddressResponse с адресом

    Raises:
        HTTPException: 404, если телефон не найден
    """
    try:
        return await service.get_address_by_phone(phone)
    except PhoneNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=e.message,
        )


@router.post(
    "",
    response_model=PhoneAddressResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Создать новую связку телефон-адрес",
    description="Создаёт новую связку телефон-адрес. "
    "Сохраняет данные в Redis, используя номер телефона в качестве ключа.",
)
async def create_phone_address(
    data: PhoneAddressCreate,
    service: PhoneServiceDependency,
) -> PhoneAddressResponse:
    """
    Зарегистрировать новую связку телефон-адрес в системе.

    Используется при первом обращении клиента или регистрации нового пользователя.

    Args:
        data: Данные для создания (телефон и адрес)
        service: Сервис для работы с телефонами

    Returns:
        PhoneAddressResponse с созданной связкой

    Raises:
        HTTPException: 409, если телефон уже существует
    """
    try:
        return await service.create_phone_address(data.phone, data.address)
    except PhoneAlreadyExistsError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=e.message,
        )


@router.put(
    "/{phone}",
    response_model=PhoneAddressResponse,
    status_code=status.HTTP_200_OK,
    summary="Обновить адрес для телефона",
    description="Обновляет адрес для указанного номера телефона. ",
)
async def update_phone_address(
    phone: str,
    data: PhoneAddressUpdate,
    service: PhoneServiceDependency,
) -> PhoneAddressResponse:
    """
    Актуализировать адрес клиента.

    Используется когда клиент переехал или изменил адрес доставки.

    Args:
        phone: Номер телефона
        data: Новый адрес
        service: Сервис для работы с телефонами

    Returns:
        PhoneAddressResponse с обновленным адресом

    Raises:
        HTTPException: 404, если телефон не найден
    """
    try:
        return await service.update_phone_address(phone, data.address)
    except PhoneNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=e.message,
        )


@router.delete(
    "/{phone}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Удалить запись телефона",
    description="Удаляет запись из Redis. "
    "Используется для удаления устаревших или ошибочных данных из системы.",
)
async def delete_phone(
    phone: str,
    service: PhoneServiceDependency,
) -> None:
    """
    Удалить устаревшие или ошибочные данные из системы.

    Args:
        phone: Номер телефона
        service: Сервис для работы с телефонами

    Raises:
        HTTPException: 404, если запись не найдена
    """
    try:
        await service.delete_phone(phone)
    except PhoneNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=e.message,
        )
