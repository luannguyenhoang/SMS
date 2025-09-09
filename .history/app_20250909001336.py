import os
from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
from twilio.rest import Client
from twilio.base.exceptions import TwilioException
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'your-secret-key-here')

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Twilio client
def get_twilio_client():
    account_sid = os.environ.get('TWILIO_ACCOUNT_SID')
    auth_token = os.environ.get('TWILIO_AUTH_TOKEN')
    
    if not account_sid or not auth_token:
        raise ValueError("Twilio credentials not found. Please check your .env file.")
    
    return Client(account_sid, auth_token)

@app.route('/')
def index():
    """Trang chủ - hiển thị form gửi SMS"""
    return render_template('index.html')

@app.route('/send_sms', methods=['POST'])
def send_sms():
    """API endpoint để gửi SMS"""
    try:
        # Lấy dữ liệu từ form
        to_number = request.form.get('to_number')
        message_body = request.form.get('message')
        from_number = os.environ.get('TWILIO_PHONE_NUMBER')
        
        # Validate input
        if not to_number or not message_body:
            return jsonify({
                'success': False,
                'error': 'Số điện thoại và nội dung tin nhắn không được để trống'
            }), 400
        
        # Gửi SMS
        client = get_twilio_client()
        message = client.messages.create(
            body=message_body,
            from_=from_number,
            to=to_number
        )
        
        logger.info(f"SMS sent successfully. SID: {message.sid}")
        
        return jsonify({
            'success': True,
            'message_sid': message.sid,
            'status': message.status,
            'to': message.to,
            'from': message.from_
        })
        
    except TwilioException as e:
        logger.error(f"Twilio error: {str(e)}")
        return jsonify({
            'success': False,
            'error': f'Lỗi Twilio: {str(e)}'
        }), 500
        
    except ValueError as e:
        logger.error(f"Configuration error: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
        
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Có lỗi xảy ra khi gửi tin nhắn'
        }), 500

@app.route('/sms_status/<message_sid>')
def sms_status(message_sid):
    """Kiểm tra trạng thái SMS"""
    try:
        client = get_twilio_client()
        message = client.messages(message_sid).fetch()
        
        return jsonify({
            'success': True,
            'status': message.status,
            'to': message.to,
            'from': message.from_,
            'body': message.body,
            'date_created': message.date_created.isoformat(),
            'date_sent': message.date_sent.isoformat() if message.date_sent else None,
            'error_code': message.error_code,
            'error_message': message.error_message
        })
        
    except TwilioException as e:
        return jsonify({
            'success': False,
            'error': f'Lỗi khi lấy thông tin SMS: {str(e)}'
        }), 500

@app.route('/webhook', methods=['POST'])
def webhook():
    """Webhook để nhận SMS phản hồi"""
    from_number = request.form.get('From')
    message_body = request.form.get('Body')
    
    logger.info(f"Received SMS from {from_number}: {message_body}")
    
    # Xử lý tin nhắn phản hồi ở đây
    # Có thể lưu vào database, gửi email thông báo, etc.
    
    return "OK", 200

if __name__ == '__main__':
    # Kiểm tra cấu hình Twilio
    try:
        client = get_twilio_client()
        logger.info("Twilio client initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize Twilio client: {e}")
        print("⚠️  Cảnh báo: Không thể kết nối Twilio. Vui lòng kiểm tra file .env")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
