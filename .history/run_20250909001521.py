#!/usr/bin/env python3
"""
Script để chạy ứng dụng SMS Sender
"""

import os
import sys
from app import app

if __name__ == '__main__':
    # Kiểm tra file .env
    if not os.path.exists('.env'):
        print("❌ Không tìm thấy file .env")
        print("📝 Vui lòng sao chép .env.example thành .env và cấu hình Twilio credentials")
        print("💡 Chạy: copy .env.example .env")
        sys.exit(1)
    
    # Kiểm tra Twilio credentials
    from dotenv import load_dotenv
    load_dotenv()
    
    required_vars = ['TWILIO_ACCOUNT_SID', 'TWILIO_AUTH_TOKEN', 'TWILIO_PHONE_NUMBER']
    missing_vars = [var for var in required_vars if not os.environ.get(var) or os.environ.get(var) == f'your_{var.lower()}_here']
    
    if missing_vars:
        print("❌ Thiếu cấu hình Twilio:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\n📝 Vui lòng cập nhật file .env với thông tin Twilio của bạn")
        print("🔗 Lấy thông tin tại: https://console.twilio.com")
        sys.exit(1)
    
    print("🚀 Đang khởi động SMS Sender...")
    print("🌐 Truy cập: http://localhost:5000")
    print("⏹️  Nhấn Ctrl+C để dừng")
    print("-" * 50)
    
    try:
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 Tạm biệt!")
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        sys.exit(1)
