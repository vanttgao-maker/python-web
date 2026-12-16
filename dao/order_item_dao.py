"""DAO cho bảng order_items.

id, quantity, price, order_id, product_id
"""

from dao.base_dao import BaseDAO
from models import OrderItem


class OrderItemDAO(BaseDAO):
    @staticmethod
    def _to_model(row):
        if row is None:
            return None
        return OrderItem(
            id=row["id"],
            quantity=row["quantity"],
            price=row["price"],
            order_id=row["order_id"],
            product_id=row["product_id"],
        )

    def create(self, item: OrderItem) -> int:
        sql = """
            INSERT INTO order_items (quantity, price, order_id, product_id)
            VALUES (%s, %s, %s, %s)
        """
        params = (item.quantity, item.price, item.order_id, item.product_id)
        item.id = self._insert(sql, params)
        return item.id

    def get_by_id(self, item_id: int):
        row = self._fetch_one(
            "SELECT * FROM order_items WHERE id = %s", (item_id,)
        )
        return self._to_model(row)

    def get_by_order(self, order_id: int):
        sql = "SELECT * FROM order_items WHERE order_id = %s ORDER BY id"
        rows = self._fetch_all(sql, (order_id,))
        return [self._to_model(row) for row in rows]

    def get_all(self):
        rows = self._fetch_all("SELECT * FROM order_items ORDER BY id")
        return [self._to_model(row) for row in rows]

    def update(self, item: OrderItem) -> bool:
        sql = """
            UPDATE order_items
            SET quantity = %s, price = %s, order_id = %s, product_id = %s
            WHERE id = %s
        """
        params = (item.quantity, item.price, item.order_id, item.product_id, item.id)
        return self._execute(sql, params) > 0

    def delete(self, item_id: int) -> bool:
        sql = "DELETE FROM order_items WHERE id = %s"
        return self._execute(sql, (item_id,)) > 0
