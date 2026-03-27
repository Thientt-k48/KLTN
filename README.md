
HƯỚNG DẪN KHỞI CHẠY (RUN DOCS)

**BƯỚC 1: Cấu hình Môi trường**
1. Đảm bảo Server đã cài đặt Docker và Docker Compose.
2. Copy file `.env` vào bên trong thư mục `backend/` và `frontend/`. 
3. *Lưu ý: Mở file `frontend/.env` và thay đổi `http://localhost:8000` thành `http://<IP_PUBLIC_CỦA_SERVER>:8000` (nếu chạy trên Server).*

**BƯỚC 2: Khởi chạy các dịch vụ**
Mở Terminal tại thư mục chứa file `docker-compose.yml` (thư mục gốc) và chạy lệnh sau để build và bật toàn bộ hệ thống:
```bash
docker-compose up -d --build
```
**BƯỚC 3: Nạp dữ liệu tự động (Chỉ chạy 1 lần duy nhất)**
Sau khi hệ thống đã Up, chạy tuần tự 3 lệnh Bash sau để nạp data vào các Database:
```bash
docker exec -it kltn_postgres bash /docker/import-postgres.sh
docker exec -it kltn_mongo bash /docker/import-mongo.sh
docker exec -it kltn_neo4j bash /docker/import-neo4j.sh
```
**BƯỚC 4: Nghiệm thu Hệ thống**
Hệ thống đã sẵn sàng hoạt động tại các cổng (Ports) sau:

Web Frontend: http://localhost:80 (Giao diện người dùng)

API Backend: http://localhost:8000

MinIO Web Console: http://localhost:9001 (Tài khoản: minioadmin / minioadmin)

Neo4j Browser: http://localhost:7474