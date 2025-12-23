# HƯỚNG DẪN

Đây là chương trình hoàn chỉnh sử dụng FastAPI để tạo WebAPI với đầy đủ tính năng CRUD cho hai bảng dữ liệu nltt_mtmn và sx_phutai.

## Cài đặt các thư viện cần thiết 

```bash
pip install -r requirements.txt
```

## Chạy chương trình và sử dụng nhanh

```shell
python main.py
```

Chạy trên máy chủ

```shell
uvicorn main:app --reload
```

Link truy cập __Swagger UI:__ để dùng thử: http://127.0.0.1:8000/docs

## Cấu trúc thư mục

- __.env__ (Chứa tham số kết nối)
- __database.py__ (Cấu hình kết nối DB)
- __models.py__ (Định nghĩa bảng dữ liệu)
- __schemas.py__ (Định nghĩa dữ liệu đầu vào/đầu ra)
- __main.py__ (Xử lý API chính)

Trong đó file __.env__ có dạng

```yaml
SQLSERVER_USER=demo
SQLSERVER_PASSWORD=.........
SQLSERVER_SERVER=sqlserver.toolhub.app
SQLSERVER_DATABASE=demo
SQLSERVER_DRIVER=SQL Server
SQLSERVER_TRUST=yes
```

