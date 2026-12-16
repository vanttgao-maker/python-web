"""Ứng dụng web quản lý sản phẩm bằng Flask, dùng lại lớp DAO.

Route chỉ gọi DAO, không viết SQL trực tiếp.
Chạy ở thư mục gốc của project:
    pip install -r requirements.txt
    python web_app.py
Rồi mở trình duyệt: http://127.0.0.1:5000
"""

from decimal import Decimal, InvalidOperation

from flask import Flask, redirect, render_template_string, request, url_for

from dao import CategoryDAO, ProductDAO
from models import Product

app = Flask(__name__)
product_dao = ProductDAO()
category_dao = CategoryDAO()

PAGE = """
<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <title>Quản lý sản phẩm - eshop</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 30px; }
    table { border-collapse: collapse; width: 100%; margin-top: 15px; }
    th, td { border: 1px solid #ccc; padding: 8px; text-align: left; }
    th { background: #f0f0f0; }
    input, select { padding: 6px; margin: 3px; }
    button { padding: 6px 14px; cursor: pointer; }
    .error { color: red; }
  </style>
</head>
<body>
  <h1>Quản lý sản phẩm - eshop</h1>

  <form method="get" action="/">
    <input name="q" value="{{ q }}" placeholder="Tìm theo tên sản phẩm">
    <button type="submit">Tìm kiếm</button>
    <a href="/">Làm mới</a>
  </form>

  {% if error %}<p class="error">{{ error }}</p>{% endif %}

  <h2>{% if editing %}Sửa sản phẩm #{{ editing.id }}{% else %}Thêm sản phẩm{% endif %}</h2>
  <form method="post" action="{{ '/products/' ~ editing.id ~ '/edit' if editing else '/products' }}">
    <input name="name" placeholder="Tên sản phẩm" required
           value="{{ editing.name if editing else '' }}">
    <input name="description" placeholder="Mô tả"
           value="{{ editing.description if editing and editing.description else '' }}">
    <input name="price" placeholder="Giá, ví dụ 24990000" required
           value="{{ editing.price|int if editing else '' }}">
    <input name="quantity" placeholder="Tồn kho" required
           value="{{ editing.quantity if editing else 0 }}">
    <select name="category_id">
      {% for c in categories %}
      <option value="{{ c.id }}"
        {% if editing and editing.category_id == c.id %}selected{% endif %}>
        {{ c.id }} - {{ c.name }}
      </option>
      {% endfor %}
    </select>
    <button type="submit">{{ 'Lưu' if editing else 'Thêm' }}</button>
    {% if editing %}<a href="/">Hủy</a>{% endif %}
  </form>

  <table>
    <tr>
      <th>ID</th><th>Tên sản phẩm</th><th>Giá (VND)</th>
      <th>Tồn kho</th><th>Danh mục</th><th>Ngày tạo</th><th>Thao tác</th>
    </tr>
    {% for p in products %}
    <tr>
      <td>{{ p.id }}</td>
      <td>{{ p.name }}</td>
      <td>{{ '{:,.0f}'.format(p.price).replace(',', '.') }}</td>
      <td>{{ p.quantity }}</td>
      <td>{{ category_names.get(p.category_id, p.category_id) }}</td>
      <td>{{ p.created_at or '' }}</td>
      <td>
        <a href="/?edit={{ p.id }}">Sửa</a>
        <form method="post" action="/products/{{ p.id }}/delete" style="display:inline"
              onsubmit="return confirm('Xóa sản phẩm #{{ p.id }}?')">
          <button type="submit">Xóa</button>
        </form>
      </td>
    </tr>
    {% endfor %}
  </table>
</body>
</html>
"""


def render(error=None):
    q = request.args.get("q", "").strip()
    categories = category_dao.get_all()
    products = product_dao.search_by_name(q) if q else product_dao.get_all()
    editing = None
    edit_id = request.args.get("edit")
    if edit_id:
        editing = product_dao.get_by_id(int(edit_id))
    return render_template_string(
        PAGE,
        q=q,
        error=error,
        categories=categories,
        category_names={c.id: c.name for c in categories},
        products=products,
        editing=editing,
    )


def read_form():
    name = request.form.get("name", "").strip()
    if not name:
        raise ValueError("Bạn chưa nhập tên sản phẩm.")
    try:
        price = Decimal(request.form["price"].strip().replace(".", "").replace(",", ""))
        quantity = int(request.form["quantity"].strip())
        category_id = int(request.form["category_id"])
    except (InvalidOperation, ValueError, KeyError):
        raise ValueError("Giá, tồn kho và danh mục phải hợp lệ.")
    return Product(
        name=name,
        description=request.form.get("description", "").strip() or None,
        price=price,
        quantity=quantity,
        view=0,
        category_id=category_id,
    )


@app.route("/")
def index():
    try:
        return render()
    except Exception as exc:
        return f"Lỗi kết nối MySQL: {exc}", 500


@app.route("/products", methods=["POST"])
def create_product():
    try:
        product_dao.create(read_form())
    except Exception as exc:
        return render(error=str(exc)), 400
    return redirect(url_for("index"))


@app.route("/products/<int:product_id>/edit", methods=["POST"])
def update_product(product_id):
    try:
        product = read_form()
        old = product_dao.get_by_id(product_id)
        product.id = product_id
        product.view = old.view if old else 0
        product_dao.update(product)
    except Exception as exc:
        return render(error=str(exc)), 400
    return redirect(url_for("index"))


@app.route("/products/<int:product_id>/delete", methods=["POST"])
def delete_product(product_id):
    try:
        product_dao.delete(product_id)
    except Exception as exc:
        return render(
            error=f"Không xóa được: {exc} Sản phẩm có thể đang nằm trong đơn hàng."
        ), 400
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
