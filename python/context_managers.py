"""Контекстные менеджеры для управления ресурсами.

См. лекцию 6: слайд 7 (with, __enter__, __exit__),
слайд 8 (@contextmanager), слайд 9 (контекстный менеджер для БД).
"""

import sqlite3
import time
from contextlib import contextmanager
from typing import Iterator

from python.exceptions import StorageError


@contextmanager
def db_transaction(db_path: str) -> Iterator[sqlite3.Connection]:
    """Открывает соединение с БД, управляет транзакцией."""
    try:
        conn = sqlite3.connect(db_path)
    except sqlite3.Error as e:
        raise StorageError("открытие БД", e) from e

    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


@contextmanager
def timer() -> Iterator[None]:
    """Контекстный менеджер для замера времени выполнения блока."""
    start = time.perf_counter()
    try:
        yield
    finally:
        print(f"Прошло: {time.perf_counter() - start:.2f}с")


def create_table(conn: sqlite3.Connection) -> None:
    """Создаёт таблицу products, если её нет."""
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS products "
        "(id INTEGER PRIMARY KEY, name TEXT, price REAL)"
    )