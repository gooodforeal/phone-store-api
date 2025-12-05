"""Доменные исключения приложения."""


class DomainException(Exception):
    """Базовое исключение для всех доменных ошибок."""

    def __init__(self, message: str) -> None:
        """Инициализация доменного исключения."""
        self.message = message
        super().__init__(self.message)


class PhoneNotFoundError(DomainException):
    """Исключение, возникающее когда телефон не найден в системе."""

    def __init__(self, phone: str) -> None:
        """Инициализация ошибки отсутствия телефона."""
        self.phone = phone
        message = f"Телефон {phone} не найден"
        super().__init__(message)


class PhoneAlreadyExistsError(DomainException):
    """Исключение, возникающее когда телефон уже существует в системе."""

    def __init__(self, phone: str) -> None:
        """Инициализация ошибки существующего телефона."""
        self.phone = phone
        message = f"Телефон {phone} уже существует"
        super().__init__(message)
