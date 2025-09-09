# SMS Sender - Ứng Dụng Gửi SMS với Twilio

Ứng dụng web hiện đại để gửi tin nhắn SMS sử dụng Twilio API, được xây dựng với Flask và giao diện Bootstrap responsive.

## ✨ Tính Năng

- 📱 **Gửi SMS đơn lẻ** - Gửi tin nhắn đến một số điện thoại
- 👥 **Gửi SMS hàng loạt** - Gửi tin nhắn đến nhiều số điện thoại cùng lúc
- 📊 **Theo dõi trạng thái** - Xem kết quả gửi tin nhắn chi tiết
- 🎨 **Giao diện đẹp** - UI/UX hiện đại với Bootstrap 5
- 📱 **Responsive** - Hoạt động tốt trên mọi thiết bị
- 🔒 **Bảo mật** - Quản lý cấu hình an toàn với environment variables
- ⚡ **Nhanh chóng** - Gửi tin nhắn nhanh chóng và ổn định

## 🚀 Cài Đặt

### 1. Yêu Cầu Hệ Thống

- Python 3.7+
- pip (Python package manager)
- Tài khoản Twilio (miễn phí)

### 2. Cài Đặt Dependencies

```bash
# Clone hoặc tải project về
cd SMS

# Cài đặt các package cần thiết
pip install -r requirements.txt
```

### 3. Cấu Hình Twilio

1. Đăng ký tài khoản Twilio tại [console.twilio.com](https://console.twilio.com/)
2. Lấy thông tin từ Twilio Console:
   - Account SID
   - Auth Token
   - Phone Number (số điện thoại Twilio)

3. Tạo file `.env` trong thư mục gốc:

```env
# Twilio Configuration
TWILIO_ACCOUNT_SID=your_account_sid_here
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_PHONE_NUMBER=your_twilio_phone_number_here

# Flask Configuration
SECRET_KEY=your-secret-key-here
DEBUG=False
```

### 4. Chạy Ứng Dụng

```bash
# Chạy ứng dụng
python app.py
```

Truy cập ứng dụng tại: `http://localhost:5000`

## 📖 Hướng Dẫn Sử Dụng

### Gửi SMS Đơn Lẻ

1. Mở trang chủ của ứng dụng
2. Chọn tab "Gửi Đơn Lẻ"
3. Nhập số điện thoại (có mã quốc gia, VD: +84123456789)
4. Nhập nội dung tin nhắn (tối đa 1600 ký tự)
5. Nhấn "Gửi SMS"

### Gửi SMS Hàng Loạt

1. Chọn tab "Gửi Hàng Loạt"
2. Nhập danh sách số điện thoại (mỗi số một dòng)
3. Nhập nội dung tin nhắn
4. Nhấn "Gửi Hàng Loạt"

### Xem Trạng Thái Hệ Thống

- Truy cập tab "Trạng Thái" để xem:
  - Trạng thái kết nối Twilio
  - Cấu hình hệ thống
  - Thông tin thời gian hoạt động

## 🛠️ Cấu Trúc Project

```
SMS/
├── app.py                 # File chính của ứng dụng Flask
├── config.py             # Cấu hình ứng dụng
├── requirements.txt      # Danh sách dependencies
├── env_example.txt       # Ví dụ file cấu hình
├── README.md            # Hướng dẫn sử dụng
└── templates/           # Thư mục chứa HTML templates
    ├── base.html        # Template cơ sở
    ├── index.html       # Trang chủ
    ├── status.html      # Trang trạng thái
    ├── 404.html         # Trang lỗi 404
    └── 500.html         # Trang lỗi 500
```

## 🔧 API Endpoints

### POST /send_sms
Gửi SMS đơn lẻ

**Request Body:**
```json
{
    "phone_number": "+84123456789",
    "message": "Nội dung tin nhắn"
}
```

**Response:**
```json
{
    "success": true,
    "message": "SMS đã được gửi thành công!",
    "sid": "SM1234567890abcdef",
    "status": "sent"
}
```

### POST /send_bulk_sms
Gửi SMS hàng loạt

**Request Body:**
```json
{
    "phone_numbers": ["+84123456789", "+84987654321"],
    "message": "Nội dung tin nhắn"
}
```

**Response:**
```json
{
    "success": true,
    "message": "Đã gửi 2 tin nhắn thành công, 0 tin nhắn thất bại",
    "results": [...],
    "success_count": 2,
    "error_count": 0
}
```

## 🚀 Triển Khai Production

### Sử dụng Gunicorn

```bash
# Cài đặt Gunicorn
pip install gunicorn

# Chạy với Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Sử dụng Docker

Tạo file `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

## 🔒 Bảo Mật

- Sử dụng environment variables để lưu trữ thông tin nhạy cảm
- Không commit file `.env` vào git
- Sử dụng HTTPS trong production
- Validate input từ người dùng

## 📝 Ghi Chú

- Tin nhắn SMS có giới hạn 1600 ký tự
- Số điện thoại phải có định dạng quốc tế (có mã quốc gia)
- Twilio có giới hạn về số lượng tin nhắn gửi trong tài khoản trial
- Để gửi tin nhắn đến số điện thoại thật, cần nâng cấp tài khoản Twilio

## 🤝 Đóng Góp

Mọi đóng góp đều được chào đón! Vui lòng:

1. Fork project
2. Tạo feature branch
3. Commit changes
4. Push to branch
5. Tạo Pull Request

## 📄 License

MIT License - xem file LICENSE để biết thêm chi tiết.

## 🆘 Hỗ Trợ

Nếu gặp vấn đề, vui lòng:

1. Kiểm tra file log để xem lỗi chi tiết
2. Đảm bảo đã cấu hình đúng thông tin Twilio
3. Kiểm tra kết nối internet
4. Tạo issue trên GitHub

## 🔗 Liên Kết Hữu Ích

- [Twilio Documentation](https://www.twilio.com/docs/messaging/quickstart)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Bootstrap Documentation](https://getbootstrap.com/docs/5.3/)
