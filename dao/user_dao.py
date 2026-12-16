"""DAO cho bảng users: id, email, password, role."""

from dao.base_dao import BaseDAO
from models import User


class UserDAO(BaseDAO):
    @staticmethod
    def _to_model(row):
        if row is None:
            return None
        return User(
            id=row["id"],
            email=row["email"],
            password=row["password"],
            role=row["role"],
        )

    def create(self, user: User) -> int:
        sql = "INSERT INTO users (email, password, role) VALUES (%s, %s, %s)"
        user.id = self._insert(sql, (user.email, user.password, user.role))
        return user.id

    def get_by_id(self, user_id: int):
        row = self._fetch_one("SELECT * FROM users WHERE id = %s", (user_id,))
        return self._to_model(row)

    def get_by_email(self, email: str):
        row = self._fetch_one("SELECT * FROM users WHERE email = %s", (email,))
        return self._to_model(row)

    def get_all(self):
        rows = self._fetch_all("SELECT * FROM users ORDER BY id")
        return [self._to_model(row) for row in rows]

    def update(self, user: User) -> bool:
        sql = "UPDATE users SET email = %s, password = %s, role = %s WHERE id = %s"
        params = (user.email, user.password, user.role, user.id)
        return self._execute(sql, params) > 0

    def delete(self, user_id: int) -> bool:
        return self._execute("DELETE FROM users WHERE id = %s", (user_id,)) > 0
