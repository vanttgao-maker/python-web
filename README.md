# python-web

Ứng dụng web quản lý sản phẩm bằng Flask, phát triển từ repo python-dao.
Các route trong `web_app.py` chỉ gọi lớp DAO (`dao/`), không viết SQL trực tiếp.

## Chạy ứng dụng

1. Đảm bảo MySQL đang chạy và đã tạo database `eshop` bằng `schema.sql`.
2. Sửa mật khẩu MySQL trong `config.py` nếu cần.
3. Cài thư viện và chạy:

```powershell
pip install -r requirements.txt
python them_san_pham_mau.py
python web_app.py
```

4. Mở trình duyệt tại http://127.0.0.1:5000

## Route chính

- `GET /` : danh sách sản phẩm, tìm kiếm bằng `?q=...`, sửa bằng `?edit=<id>`
- `POST /products` : thêm sản phẩm, gọi `product_dao.create(...)`
- `POST /products/<id>/edit` : sửa sản phẩm, gọi `product_dao.update(...)`
- `POST /products/<id>/delete` : xóa sản phẩm, gọi `product_dao.delete(...)`
