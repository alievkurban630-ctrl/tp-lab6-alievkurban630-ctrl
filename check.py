from python.models import Address, Product
from python.exceptions import AppError, ValidationError, NotFoundError, StorageError
from python.context_managers import db_transaction, create_table, timer
from python.generics import Box, first, map_list, filter_list, reduce_list

try:
    raise ValidationError("age", "не может быть отрицательным")
except AppError as e:
    print("exception:", e)

with db_transaction("app.db") as conn:
    create_table(conn)
    conn.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("Кофе", 350.0))

with timer():
    _ = sum(range(100000))

print(Box(10).map(lambda x: x * 2).map(str))
print(first([1, 2, 3]), first([]))
print(map_list([1, 2, 3], lambda x: x * 2))
print(filter_list([1, 2, 3, 4], lambda x: x % 2 == 0))
print(reduce_list([1, 2, 3, 4], 0, lambda a, b: a + b))