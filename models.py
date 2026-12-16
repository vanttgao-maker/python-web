"""Các model tương ứng với 5 bảng trong sơ đồ cơ sở dữ liệu eshop."""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Optional


@dataclass
class User:
    email: str
    password: str
    role: str = "customer"
    id: Optional[int] = None


@dataclass
class Category:
    name: str
    thumbnail: Optional[str] = None
    id: Optional[int] = None


@dataclass
class Product:
    name: str
    description: Optional[str] = None
    price: Decimal = Decimal("0")
    quantity: int = 0
    view: int = 0
    category_id: Optional[int] = None
    created_at: Optional[datetime] = None
    id: Optional[int] = None


@dataclass
class Order:
    code: str
    status: str = "pending"
    user_id: Optional[int] = None
    created_at: Optional[datetime] = None
    id: Optional[int] = None


@dataclass
class OrderItem:
    quantity: int
    price: Decimal
    order_id: Optional[int] = None
    product_id: Optional[int] = None
    id: Optional[int] = None
