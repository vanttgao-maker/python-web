"""Thêm vài sản phẩm mẫu khác nhau vào database eshop.

Chạy ở thư mục gốc của project:
    python them_san_pham_mau.py

Chạy lại nhiều lần không bị trùng: sản phẩm đã có tên thì bỏ qua.
"""

from decimal import Decimal

from dao import CategoryDAO, ProductDAO
from models import Category, Product

# (tên sản phẩm, mô tả, giá, tồn kho, tên danh mục)
SAMPLES = [
    ("Samsung Galaxy S24", "Điện thoại Samsung", "24990000", 15, "Điện thoại"),
    ("Xiaomi 14", "Điện thoại Xiaomi", "15990000", 20, "Điện thoại"),
    ("MacBook Air M3", "Laptop Apple 13 inch", "27990000", 8, "Laptop"),
    ("ASUS Vivobook 15", "Laptop ASUS cho học tập", "15990000", 12, "Laptop"),
    ("AirPods Pro 2", "Tai nghe không dây Apple", "5990000", 30, "Tai nghe"),
    ("Sony WH-1000XM5", "Tai nghe chống ồn Sony", "8490000", 18, "Tai nghe"),
    ("Apple Watch Series 10", "Đồng hồ thông minh Apple", "10490000", 14, "Đồng hồ thông minh"),
]


def get_or_create_category(category_dao, name):
    for category in category_dao.get_all():
        if category.name == name:
            return category
    category = Category(name=name)
    category_dao.create(category)
    print(f"Đã tạo danh mục mới: {name} (#{category.id})")
    return category


def main():
    category_dao = CategoryDAO()
    product_dao = ProductDAO()

    existing_names = {p.name for p in product_dao.get_all()}
    added = 0
    for name, description, price, quantity, category_name in SAMPLES:
        if name in existing_names:
            print(f"Bỏ qua (đã có): {name}")
            continue
        category = get_or_create_category(category_dao, category_name)
        product = Product(
            name=name,
            description=description,
            price=Decimal(price),
            quantity=quantity,
            view=0,
            category_id=category.id,
        )
        product_dao.create(product)
        added += 1
        print(f"Đã thêm: {name} (#{product.id}) - danh mục {category_name}")

    print(f"\nXong. Đã thêm {added} sản phẩm mới.")
    print("Mở lại app.py hoặc bấm Làm mới để xem danh sách.")


if __name__ == "__main__":
    main()
