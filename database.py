"""Tạo kết nối MySQL bằng driver mysql-connector-python.

Đây chỉ là driver kết nối, không phải ORM.
Mọi câu SQL trong project đều được tự viết trong các lớp DAO.
"""

import mysql.connector

from config import DB_CONFIG


def get_connection():
    """Trả về một kết nối mới tới database eshop."""
    return mysql.connector.connect(**DB_CONFIG)
