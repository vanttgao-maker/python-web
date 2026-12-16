"""Ví dụ sử dụng DAO: thêm, đọc, sửa dữ liệu mẫu.

Trước khi chạy:
1. Chạy schema.sql để tạo database eshop.
2. Sửa mật khẩu MySQL trong config.py.
3. pip install -r requirements.txt
4. python main.py
"""

from decimal import Decimal

from dao import CategoryDAO, OrderDAO, OrderItemDAO, ProductDAO, UserDAO
from models import Category, Order, OrderItem, Product, User


def main():
    user_dao = UserDAO()
    category_dao = CategoryDAO()
    product_dao = ProductDAO()
    order_dao = OrderDAO()
    order_item_dao = OrderItemDAO()

    # Thêm dữ liệu mẫu
    user = User(email="test@example.com", password="123456", role="customer")
    user_dao.create(user)
    print("User mới:", user)

    category = Category(name="Điện thoại", thumbnail="phone.png")
    category_dao.create(category)
    print("Category mới:", category)

    product = Product(
        name="iPhone 15",
        description="Điện thoại mẫu",
        price=Decimal("20000000"),
        quantity=10,
        view=0,
        category_id=category.id,
    )
    product_dao.create(product)
    print("Product mới:", product)

    order = Order(code="ORD001", status="pending", user_id=user.id)
    order_dao.create(order)
    print("Order mới:", order)

    item = OrderItem(
        quantity=1,
        price=product.price,
        order_id=order.id,
        product_id=product.id,
    )
    order_item_dao.create(item)
    print("Order item mới:", item)

    # Đọc lại dữ liệu
    print("\nTất cả products:", product_dao.get_all())
    print("Products theo category:", product_dao.get_by_category(category.id))
    print("Tìm product theo tên:", product_dao.search_by_name("iPhone"))
    print("Orders của user:", order_dao.get_by_user(user.id))
    print("Chi tiết order:", order_item_dao.get_by_order(order.id))

    # Sửa dữ liệu
    product.price = Decimal("19000000")
    product_dao.update(product)
    print("\nProduct sau khi sửa giá:", product_dao.get_by_id(product.id))

    # Muốn xóa dữ liệu mẫu thì bỏ dấu # ở các dòng dưới.
    # Xóa theo thứ tự ngược với khóa ngoại.
    # order_item_dao.delete(item.id)
    # order_dao.delete(order.id)
    # product_dao.delete(product.id)
    # category_dao.delete(category.id)
    # user_dao.delete(user.id)


if __name__ == "__main__":
    main()
