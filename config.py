"""Cấu hình kết nối MySQL.

Sửa DB_PASSWORD thành mật khẩu MySQL của bạn,
hoặc đặt biến môi trường DB_HOST, DB_USER, DB_PASSWORD, DB_NAME.
"""

import os

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "eshop"),
}
