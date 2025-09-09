@echo off
echo 🚀 SMS Sender - Khởi động ứng dụng
echo =====================================

REM Kiểm tra virtual environment
if not exist "venv" (
    echo ❌ Virtual environment chưa được tạo
    echo 📝 Chạy: python setup.py để cài đặt
    pause
    exit /b 1
)

REM Kiểm tra file .env
if not exist ".env" (
    echo ❌ File .env chưa được tạo
    echo 📝 Chạy: python setup.py để cài đặt
    pause
    exit /b 1
)

REM Kích hoạt virtual environment và chạy ứng dụng
echo 🔄 Đang khởi động...
venv\Scripts\python run.py

pause
