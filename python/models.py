"""Модели домена: Address, Product.

Используются в демонстрационных примерах и тестах.
"""

from dataclasses import dataclass


@dataclass
class Address:
    """Адрес. Только плоские строковые поля."""

    city: str
    street: str
    house: str


@dataclass
class Product:
    """Товар. Содержит вложенный объект Address (адрес склада)."""

    name: str
    price: float
    warehouse: Address