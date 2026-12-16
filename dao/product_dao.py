"""DAO cho bảng products.

id, name, description, price, quantity, view, category_id, created_at
"""

from dao.base_dao import BaseDAO
from models import Product


class ProductDAO(BaseDAO):
    @staticmethod
    def _to_model(row):
        if row is None:
            return None
        return Product(
            id=row["id"],
            name=row["name"],
            description=row["description"],
            price=row["price"],
            quantity=row["quantity"],
            view=row["view"],
            category_id=row["category_id"],
            created_at=row["created_at"],
        )

    def create(self, product: Product) -> int:
        sql = """
            INSERT INTO products
                (name, description, price, quantity, view, category_id)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        params = (
            product.name,
            product.description,
            product.price,
            product.quantity,
            product.view,
            product.category_id,
        )
        product.id = self._insert(sql, params)
        return product.id

    def get_by_id(self, product_id: int):
        row = self._fetch_one("SELECT * FROM products WHERE id = %s", (product_id,))
        return self._to_model(row)

    def get_all(self):
        rows = self._fetch_all("SELECT * FROM products ORDER BY id")
        return [self._to_model(row) for row in rows]

    def get_by_category(self, category_id: int):
        sql = "SELECT * FROM products WHERE category_id = %s ORDER BY id"
        rows = self._fetch_all(sql, (category_id,))
        return [self._to_model(row) for row in rows]

    def search_by_name(self, keyword: str):
        sql = "SELECT * FROM products WHERE name LIKE %s ORDER BY id"
        rows = self._fetch_all(sql, (f"%{keyword}%",))
        return [self._to_model(row) for row in rows]

    def update(self, product: Product) -> bool:
        sql = """
            UPDATE products
            SET name = %s, description = %s, price = %s,
                quantity = %s, view = %s, category_id = %s
            WHERE id = %s
        """
        params = (
            product.name,
            product.description,
            product.price,
            product.quantity,
            product.view,
            product.category_id,
            product.id,
        )
        return self._execute(sql, params) > 0

    def delete(self, product_id: int) -> bool:
        return self._execute("DELETE FROM products WHERE id = %s", (product_id,)) > 0
