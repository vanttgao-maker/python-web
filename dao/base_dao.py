"""Lớp DAO cơ sở: chứa các thao tác SQL dùng chung.

Không dùng ORM. SQL được viết trực tiếp, tham số truyền qua
placeholder %s để tránh SQL injection.
"""

from database import get_connection


class BaseDAO:
    def __init__(self, connection=None):
        # Nếu truyền connection vào thì dùng chung connection đó,
        # không truyền thì mỗi thao tác tự mở/đóng một kết nối.
        self._connection = connection

    def _open(self):
        if self._connection is not None:
            return self._connection, False
        return get_connection(), True

    def _insert(self, sql, params):
        """Chạy INSERT, trả về id vừa được tạo (lastrowid)."""
        conn, own = self._open()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, params)
            conn.commit()
            new_id = cursor.lastrowid
            cursor.close()
            return new_id
        finally:
            if own:
                conn.close()

    def _execute(self, sql, params):
        """Chạy UPDATE/DELETE, trả về số dòng bị ảnh hưởng."""
        conn, own = self._open()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, params)
            conn.commit()
            rowcount = cursor.rowcount
            cursor.close()
            return rowcount
        finally:
            if own:
                conn.close()

    def _fetch_one(self, sql, params=()):
        conn, own = self._open()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(sql, params)
            row = cursor.fetchone()
            cursor.close()
            return row
        finally:
            if own:
                conn.close()

    def _fetch_all(self, sql, params=()):
        conn, own = self._open()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(sql, params)
            rows = cursor.fetchall()
            cursor.close()
            return rows
        finally:
            if own:
                conn.close()
