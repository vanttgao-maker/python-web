"""DAO cho bảng categories: id, name, thumbnail."""

from dao.base_dao import BaseDAO
from models import Category


class CategoryDAO(BaseDAO):
    @staticmethod
    def _to_model(row):
        if row is None:
            return None
        return Category(id=row["id"], name=row["name"], thumbnail=row["thumbnail"])

    def create(self, category: Category) -> int:
        sql = "INSERT INTO categories (name, thumbnail) VALUES (%s, %s)"
        category.id = self._insert(sql, (category.name, category.thumbnail))
        return category.id

    def get_by_id(self, category_id: int):
        row = self._fetch_one(
            "SELECT * FROM categories WHERE id = %s", (category_id,)
        )
        return self._to_model(row)

    def get_all(self):
        rows = self._fetch_all("SELECT * FROM categories ORDER BY id")
        return [self._to_model(row) for row in rows]

    def update(self, category: Category) -> bool:
        sql = "UPDATE categories SET name = %s, thumbnail = %s WHERE id = %s"
        params = (category.name, category.thumbnail, category.id)
        return self._execute(sql, params) > 0

    def delete(self, category_id: int) -> bool:
        sql = "DELETE FROM categories WHERE id = %s"
        return self._execute(sql, (category_id,)) > 0
