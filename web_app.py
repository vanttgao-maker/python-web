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
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Quản lý sản phẩm - eshop</title>
  <style>
    * { box-sizing: border-box; }
    body { margin:0; font-family:"Segoe UI", Arial, sans-serif; background:#eef2f7; color:#1f2937; }
    header { background:linear-gradient(135deg,#4f46e5,#06b6d4); color:#fff; padding:28px 20px; }
    .wrap { max-width:1180px; margin:0 auto; padding:0 20px; }
    header h1 { margin:0; font-size:30px; }
    header p { margin:6px 0 0; opacity:.9; }
    main.wrap { padding-top:22px; padding-bottom:36px; }
    .stats { display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:16px; margin-bottom:18px; }
    .stat { background:#fff; border-radius:14px; padding:18px; box-shadow:0 4px 14px rgba(15,23,42,.07); }
    .stat small { color:#64748b; text-transform:uppercase; letter-spacing:.06em; font-weight:600; }
    .stat b { display:block; font-size:26px; margin-top:6px; color:#312e81; }
    .card { background:#fff; border-radius:14px; padding:20px; box-shadow:0 4px 14px rgba(15,23,42,.07); margin-bottom:18px; }
    .card h2 { margin:0 0 14px; font-size:20px; }
    .row { display:flex; flex-wrap:wrap; gap:10px; align-items:center; }
    input, select { padding:10px 12px; border:1px solid #cbd5e1; border-radius:9px; font-size:15px; background:#fff; }
    input:focus, select:focus { outline:2px solid #a5b4fc; border-color:#6366f1; }
    .grow { flex:1; min-width:180px; }
    button, .btn { border:0; border-radius:9px; padding:10px 18px; font-size:15px; cursor:pointer; text-decoration:none; display:inline-block; }
    .primary { background:#4f46e5; color:#fff; } .primary:hover { background:#4338ca; }
    .ghost { background:#e2e8f0; color:#334155; } .ghost:hover { background:#cbd5e1; }
    .danger { background:#fee2e2; color:#b91c1c; padding:7px 13px; } .danger:hover { background:#fecaca; }
    .edit { background:#dbeafe; color:#1d4ed8; padding:7px 13px; } .edit:hover { background:#bfdbfe; }
    .error { background:#fef2f2; border:1px solid #fecaca; color:#b91c1c; border-radius:10px; padding:12px 16px; }
    .tablebox { overflow-x:auto; }
    table { width:100%; border-collapse:collapse; }
    th { text-align:left; color:#475569; font-size:13px; text-transform:uppercase; letter-spacing:.05em; padding:12px; border-bottom:2px solid #e2e8f0; }
    td { padding:13px 12px; border-bottom:1px solid #eef2f7; }
    tbody tr:hover { background:#f8fafc; }
    .price { font-weight:700; color:#047857; white-space:nowrap; }
    .badge { background:#e0e7ff; color:#3730a3; border-radius:999px; padding:4px 11px; font-size:13px; font-weight:600; }
    .actions { display:flex; gap:8px; }
    .empty { text-align:center; color:#94a3b8; padding:30px; }
  </style>
</head>
<body>
  <header><div class="wrap">
    <h1>🛒 Quản lý sản phẩm - eshop</h1>
    <p>Ứng dụng web Flask dùng mô hình DAO, dữ liệu lấy trực tiếp từ MySQL</p>
  </div></header>
  <main class="wrap">
    <section class="stats">
      <div class="stat"><small>Tổng sản phẩm</small><b>{{ products|length }}</b></div>
      <div class="stat"><small>Tổng tồn kho</small><b>{{ total_stock }}</b></div>
      <div class="stat"><small>Tổng giá trị kho</small><b>{{ '{:,.0f}'.format(total_value).replace(',', '.') }} ₫</b></div>
    </section>

    {% if error %}<p class="error">⚠️ {{ error }}</p>{% endif %}

    <section class="card">
      <form class="row" method="get" action="/">
        <input class="grow" name="q" value="{{ q }}" placeholder="🔎 Tìm theo tên sản phẩm, ví dụ: Samsung">
        <button class="primary" type="submit">Tìm kiếm</button>
        <a class="btn ghost" href="/">Làm mới</a>
      </form>
    </section>

    <section class="card">
      <h2>{% if editing %}✏️ Sửa sản phẩm #{{ editing.id }}{% else %}➕ Thêm sản phẩm{% endif %}</h2>
      <form class="row" method="post" action="{{ '/products/' ~ editing.id ~ '/edit' if editing else '/products' }}">
        <input class="grow" name="name" placeholder="Tên sản phẩm" required value="{{ editing.name if editing else '' }}">
        <input class="grow" name="description" placeholder="Mô tả" value="{{ editing.description if editing and editing.description else '' }}">
        <input name="price" placeholder="Giá, ví dụ 24990000" required value="{{ editing.price|int if editing else '' }}">
        <input name="quantity" placeholder="Tồn kho" required value="{{ editing.quantity if editing else 0 }}" style="width:110px">
        <select name="category_id">
          {% for c in categories %}
          <option value="{{ c.id }}" {% if editing and editing.category_id == c.id %}selected{% endif %}>{{ c.id }} - {{ c.name }}</option>
          {% endfor %}
        </select>
        <button class="primary" type="submit">{{ '💾 Lưu' if editing else 'Thêm' }}</button>
        {% if editing %}<a class="btn ghost" href="/">Hủy</a>{% endif %}
      </form>
    </section>

    <section class="card tablebox">
      <h2>📦 Danh sách sản phẩm</h2>
      <table>
        <thead><tr><th>ID</th><th>Tên sản phẩm</th><th>Giá (VND)</th><th>Tồn kho</th><th>Danh mục</th><th>Ngày tạo</th><th>Thao tác</th></tr></thead>
        <tbody>
        {% for p in products %}
        <tr>
          <td>#{{ p.id }}</td><td><b>{{ p.name }}</b></td>
          <td class="price">{{ '{:,.0f}'.format(p.price).replace(',', '.') }}</td>
          <td>{{ p.quantity }}</td>
          <td><span class="badge">{{ category_names.get(p.category_id, p.category_id) }}</span></td>
          <td>{{ p.created_at or '' }}</td>
          <td><div class="actions">
            <a class="btn edit" href="/?edit={{ p.id }}">Sửa</a>
            <form method="post" action="/products/{{ p.id }}/delete" onsubmit="return confirm('Xóa sản phẩm #{{ p.id }}?')">
              <button class="danger" type="submit">Xóa</button>
            </form>
          </div></td>
        </tr>
        {% else %}
        <tr><td class="empty" colspan="7">Chưa có sản phẩm nào khớp tìm kiếm.</td></tr>
        {% endfor %}
        </tbody>
      </table>
    </section>
  </main>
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
        total_stock=sum(p.quantity for p in products),
        total_value=sum(p.price * p.quantity for p in products),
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
