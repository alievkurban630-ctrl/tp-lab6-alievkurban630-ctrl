"""Иерархия пользовательских исключений.

См. лекцию 6: слайд 6 (создание пользовательских исключений),
слайд 5 (иерархия исключений).
"""


class AppError(Exception):
    """Базовое исключение приложения."""

    pass


class ValidationError(AppError):
    """Ошибка валидации данных."""

    def __init__(self, field: str, message: str) -> None:
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")


class NotFoundError(AppError):
    """Объект не найден."""

    def __init__(self, entity: str, identifier: str) -> None:
        self.entity = entity
        self.identifier = identifier
        super().__init__(f"{entity} не найден: {identifier}")


class StorageError(AppError):
    """Ошибка работы с хранилищем (БД, файл)."""

    def __init__(self, operation: str, cause: Exception | None = None) -> None:
        self.operation = operation
        self.cause = cause
        message = f"Ошибка хранилища при {operation}"
        if cause is not None:
            message += f": {cause}"
        super().__init__(message)