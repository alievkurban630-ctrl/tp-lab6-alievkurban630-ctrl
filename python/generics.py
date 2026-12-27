"""Обобщённые типы и функции (дженерики).

См. лекцию 6: слайд 25 (TypeVar, Generic), слайд 26 (Box[T]),
слайд 29 (First[T]).
"""

from typing import Callable, Generic, Optional, TypeVar

T = TypeVar("T")
U = TypeVar("U")


class Box(Generic[T]):
    """Контейнер для значения."""

    def __init__(self, value: T) -> None:
        self._value = value

    def get(self) -> T:
        return self._value

    def map(self, func: Callable[[T], U]) -> "Box[U]":
        return Box(func(self._value))

    def filter(self, predicate: Callable[[T], bool]) -> Optional["Box[T]"]:
        return self if predicate(self._value) else None

    def unwrap(self) -> T:
        return self._value

    def __repr__(self) -> str:
        return f"Box({self._value!r})"


def first(items: list[T]) -> T | None:
    return items[0] if items else None


def map_list(items: list[T], func: Callable[[T], U]) -> list[U]:
    return [func(item) for item in items]


def filter_list(items: list[T], predicate: Callable[[T], bool]) -> list[T]:
    return [item for item in items if predicate(item)]


def reduce_list(items: list[T], init: U, func: Callable[[U, T], U]) -> U:
    acc = init
    for item in items:
        acc = func(acc, item)
    return acc