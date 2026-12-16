"""DAO cho bảng orders: id, code, status, user_id, created_at."""

from dao.base_dao import BaseDAO
from models import Order


class OrderDAO(BaseDAO):
    @staticmethod
    def _to_model(row):
        if row is None:
            return None
        return Order(
            id=row["id"],
            code=row["code"],
            status=row["status"],
            user_id=row["user_id"],
            created_at=row["created_at"],
        )

    def create(self, order: Order) -> int:
        sql = "INSERT INTO orders (code, status, user_id) VALUES (%s, %s, %s)"
        order.id = self._insert(sql, (order.code, order.status, order.user_id))
        return order.id

    def get_by_id(self, order_id: int):
        row = self._fetch_one("SELECT * FROM orders WHERE id = %s", (order_id,))
        return self._to_model(row)

    def get_by_code(self, code: str):
        row = self._fetch_one("SELECT * FROM orders WHERE code = %s", (code,))
        return self._to_model(row)

    def get_by_user(self, user_id: int):
        sql = "SELECT * FROM orders WHERE user_id = %s ORDER BY id"
        rows = self._fetch_all(sql, (user_id,))
        return [self._to_model(row) for row in rows]

    def get_all(self):
        rows = self._fetch_all("SELECT * FROM orders ORDER BY id")
        return [self._to_model(row) for row in rows]

    def update(self, order: Order) -> bool:
        sql = "UPDATE orders SET code = %s, status = %s, user_id = %s WHERE id = %s"
        params = (order.code, order.status, order.user_id, order.id)
        return self._execute(sql, params) > 0

    def delete(self, order_id: int) -> bool:
        return self._execute("DELETE FROM orders WHERE id = %s", (order_id,)) > 0
