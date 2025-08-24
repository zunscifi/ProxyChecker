# Proxy Checker

Chương trình kiểm tra proxy còn hoạt động hay không, hỗ trợ nhiều loại proxy và định dạng input linh hoạt.

## Tính năng

- ✅ Kiểm tra proxy có hoạt động hay không
- ✅ Xác định loại proxy (HTTP, HTTPS, SOCKS4, SOCKS5)
- ✅ Hỗ trợ định dạng input: `ip:port:username:pass`
- ✅ Kiểm tra nhiều proxy cùng lúc với đa luồng
- ✅ Đo thời gian phản hồi của proxy
- ✅ Xuất kết quả ra file JSON
- ✅ Giao diện dòng lệnh dễ sử dụng

## Cài đặt

1. **Clone repository:**
```bash
git clone <repository-url>
cd ProxyChecker
```

2. **Cài đặt dependencies:**
```bash
pip install -r requirements.txt
```

## Cách sử dụng

### 1. Kiểm tra một proxy

```bash
python proxy_checker.py -p "192.168.1.1:8080:username:password"
```

### 2. Kiểm tra từ file

Tạo file `proxies.txt` với nội dung:
```
192.168.1.1:8080:user1:pass1
192.168.1.2:8080:user2:pass2
10.0.0.1:3128
```

Sau đó chạy:
```bash
python proxy_checker.py -f proxies.txt
```

### 3. Lưu kết quả ra file JSON

```bash
python proxy_checker.py -f proxies.txt -o results.json
```

### 4. Tùy chỉnh timeout và số luồng

```bash
python proxy_checker.py -f proxies.txt -t 15 -w 20
```

## Tham số dòng lệnh

| Tham số | Mô tả | Mặc định |
|---------|-------|----------|
| `-p, --proxy` | Proxy string (ip:port:username:pass) | - |
| `-f, --file` | File chứa danh sách proxy | - |
| `-t, --timeout` | Timeout cho mỗi request (giây) | 10 |
| `-w, --workers` | Số luồng tối đa | 10 |
| `-o, --output` | File output JSON | proxy_results.json |
| `-h, --help` | Hiển thị trợ giúp | - |

## Định dạng input

Chương trình hỗ trợ các định dạng sau:

- `ip:port` - Proxy không cần xác thực
- `ip:port:username` - Proxy với username
- `ip:port:username:password` - Proxy với username và password

## Ví dụ output

### Kiểm tra một proxy:
```
Đang kiểm tra proxy: 192.168.1.1:8080:user:pass

==================================================
KẾT QUẢ KIỂM TRA PROXY
==================================================
✓ Proxy: 192.168.1.1:8080:user:pass
✓ Loại: HTTP
✓ Thời gian phản hồi: 0.245s
✓ Trạng thái: Hoạt động
```

### Kiểm tra nhiều proxy:
```
Đang kiểm tra 3 proxy từ file: proxies.txt
==================================================
✓ Đã kiểm tra: 192.168.1.1:8080:user:pass - Hoạt động
✓ Đã kiểm tra: 192.168.1.2:8080:user2:pass2 - Không hoạt động
✓ Đã kiểm tra: 10.0.0.1:3128 - Hoạt động

==================================================
THỐNG KÊ KẾT QUẢ
==================================================
Tổng số proxy: 3
Proxy hoạt động: 2
Proxy không hoạt động: 1
Tỷ lệ thành công: 66.7%

==================================================
PROXY HOẠT ĐỘNG
==================================================
✓ 192.168.1.1:8080:user:pass - HTTP - 0.245s
✓ 10.0.0.1:3128 - SOCKS5 - 0.156s

✓ Đã lưu kết quả vào file: proxy_results.json
```

## Cấu trúc file output JSON

```json
[
  {
    "proxy_string": "192.168.1.1:8080:user:pass",
    "ip": "192.168.1.1",
    "port": "8080",
    "username": "user",
    "password": "pass",
    "working": true,
    "proxy_type": "HTTP",
    "response_time": 0.245,
    "error": null
  }
]
```

## Lưu ý

- Chương trình sẽ tự động thử các loại proxy khác nhau cho đến khi tìm thấy loại hoạt động
- Timeout mặc định là 10 giây cho mỗi request
- Số luồng mặc định là 10 để tránh quá tải
- Kết quả được lưu vào file JSON để dễ dàng xử lý sau này

## Xử lý lỗi

Chương trình xử lý các lỗi phổ biến:
- Proxy không hoạt động
- Timeout kết nối
- Lỗi xác thực
- Định dạng proxy không hợp lệ

## Đóng góp

Mọi đóng góp đều được chào đón! Hãy tạo issue hoặc pull request nếu bạn muốn cải thiện chương trình.
