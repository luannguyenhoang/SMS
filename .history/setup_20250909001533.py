#!/usr/bin/env python3
"""
Script cài đặt tự động cho SMS Sender
"""

import os
import sys
import subprocess
import shutil

def run_command(command, description):
    """Chạy lệnh và hiển thị kết quả"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} thành công")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} thất bại: {e}")
        if e.stdout:
            print(f"Output: {e.stdout}")
        if e.stderr:
            print(f"Error: {e.stderr}")
        return False

def check_python():
    """Kiểm tra Python version"""
    print("🐍 Kiểm tra Python...")
    if sys.version_info < (3, 7):
        print("❌ Cần Python 3.7 trở lên")
        print(f"   Phiên bản hiện tại: {sys.version}")
        return False
    print(f"✅ Python {sys.version.split()[0]} - OK")
    return True

def create_virtual_env():
    """Tạo virtual environment"""
    if os.path.exists('venv'):
        print("📁 Virtual environment đã tồn tại")
        return True
    
    return run_command('python -m venv venv', 'Tạo virtual environment')

def activate_and_install():
    """Kích hoạt venv và cài đặt packages"""
    if os.name == 'nt':  # Windows
        activate_cmd = 'venv\\Scripts\\activate'
        pip_cmd = 'venv\\Scripts\\pip'
    else:  # Unix/Linux/macOS
        activate_cmd = 'source venv/bin/activate'
        pip_cmd = 'venv/bin/pip'
    
    # Cài đặt packages
    return run_command(f'{pip_cmd} install -r requirements.txt', 'Cài đặt dependencies')

def setup_env_file():
    """Tạo file .env từ .env.example"""
    if os.path.exists('.env'):
        print("📄 File .env đã tồn tại")
        return True
    
    if os.path.exists('.env.example'):
        shutil.copy('.env.example', '.env')
        print("✅ Đã tạo file .env từ .env.example")
        print("📝 Vui lòng cập nhật file .env với thông tin Twilio của bạn")
        return True
    else:
        print("❌ Không tìm thấy file .env.example")
        return False

def main():
    """Hàm chính"""
    print("🚀 SMS Sender - Cài đặt tự động")
    print("=" * 50)
    
    # Kiểm tra Python
    if not check_python():
        sys.exit(1)
    
    # Tạo virtual environment
    if not create_virtual_env():
        sys.exit(1)
    
    # Cài đặt packages
    if not activate_and_install():
        sys.exit(1)
    
    # Tạo file .env
    if not setup_env_file():
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("🎉 Cài đặt hoàn tất!")
    print("\n📋 Bước tiếp theo:")
    print("1. Cập nhật file .env với thông tin Twilio:")
    print("   - TWILIO_ACCOUNT_SID")
    print("   - TWILIO_AUTH_TOKEN") 
    print("   - TWILIO_PHONE_NUMBER")
    print("\n2. Chạy ứng dụng:")
    if os.name == 'nt':  # Windows
        print("   venv\\Scripts\\python run.py")
    else:  # Unix/Linux/macOS
        print("   venv/bin/python run.py")
    print("\n3. Truy cập: http://localhost:5000")
    print("\n🔗 Lấy thông tin Twilio tại: https://console.twilio.com")

if __name__ == '__main__':
    main()
