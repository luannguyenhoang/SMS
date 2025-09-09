from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
from twilio.rest import Client
from twilio.base.exceptions import TwilioException
import os
from config_real import Config
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config.from_object(Config)

# Initialize Twilio client
try:
    client = Client(app.config['TWILIO_ACCOUNT_SID'], app.config['TWILIO_AUTH_TOKEN'])
    logger.info("Twilio client initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize Twilio client: {e}")
    client = None

@app.route('/')
def index():
    """Trang chủ - hiển thị form gửi SMS"""
    return render_template('index.html')

@app.route('/send_sms', methods=['POST'])
def send_sms():
    """API endpoint để gửi SMS"""
    try:
        data = request.get_json()
        
        # Validate input
        if not data:
            return jsonify({'success': False, 'message': 'Không có dữ liệu được gửi'}), 400
        
        phone_number = data.get('phone_number', '').strip()
        message = data.get('message', '').strip()
        
        if not phone_number:
            return jsonify({'success': False, 'message': 'Vui lòng nhập số điện thoại'}), 400
        
        if not message:
            return jsonify({'success': False, 'message': 'Vui lòng nhập nội dung tin nhắn'}), 400
        
        if len(message) > app.config['MAX_MESSAGE_LENGTH']:
            return jsonify({'success': False, 'message': f'Tin nhắn quá dài. Tối đa {app.config["MAX_MESSAGE_LENGTH"]} ký tự'}), 400
        
        # Clean phone number: remove all spaces and ensure proper format
        phone_number = phone_number.replace(' ', '').replace('-', '').replace('(', '').replace(')', '')
        
        # Validate phone number format (basic validation)
        if not phone_number.startswith('+'):
            phone_number = '+' + phone_number
        
        # Check if Twilio client is available
        if not client:
            return jsonify({'success': False, 'message': 'Twilio chưa được cấu hình đúng cách'}), 500
        
        # Send SMS
        message_obj = client.messages.create(
            body=message,
            from_=app.config['TWILIO_PHONE_NUMBER'],
            to=phone_number
        )
        
        logger.info(f"SMS sent successfully. SID: {message_obj.sid}")
        
        return jsonify({
            'success': True, 
            'message': 'SMS đã được gửi thành công!',
            'sid': message_obj.sid,
            'status': message_obj.status
        })
        
    except TwilioException as e:
        logger.error(f"Twilio error: {e}")
        return jsonify({'success': False, 'message': f'Lỗi Twilio: {str(e)}'}), 500
    
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return jsonify({'success': False, 'message': f'Lỗi không mong muốn: {str(e)}'}), 500

@app.route('/send_bulk_sms', methods=['POST'])
def send_bulk_sms():
    """API endpoint để gửi SMS hàng loạt"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'success': False, 'message': 'Không có dữ liệu được gửi'}), 400
        
        phone_numbers = data.get('phone_numbers', [])
        message = data.get('message', '').strip()
        
        if not phone_numbers:
            return jsonify({'success': False, 'message': 'Vui lòng nhập danh sách số điện thoại'}), 400
        
        if not message:
            return jsonify({'success': False, 'message': 'Vui lòng nhập nội dung tin nhắn'}), 400
        
        if len(message) > app.config['MAX_MESSAGE_LENGTH']:
            return jsonify({'success': False, 'message': f'Tin nhắn quá dài. Tối đa {app.config["MAX_MESSAGE_LENGTH"]} ký tự'}), 400
        
        if not client:
            return jsonify({'success': False, 'message': 'Twilio chưa được cấu hình đúng cách'}), 500
        
        results = []
        success_count = 0
        error_count = 0
        
        for phone_number in phone_numbers:
            try:
                # Clean and format phone number
                formatted_number = phone_number.strip().replace(' ', '').replace('-', '').replace('(', '').replace(')', '')
                if not formatted_number.startswith('+'):
                    formatted_number = '+' + formatted_number
                
                # Send SMS
                message_obj = client.messages.create(
                    body=message,
                    from_=app.config['TWILIO_PHONE_NUMBER'],
                    to=formatted_number
                )
                
                results.append({
                    'phone_number': formatted_number,
                    'success': True,
                    'sid': message_obj.sid,
                    'status': message_obj.status
                })
                success_count += 1
                
            except TwilioException as e:
                results.append({
                    'phone_number': formatted_number,
                    'success': False,
                    'error': str(e)
                })
                error_count += 1
                logger.error(f"Failed to send SMS to {formatted_number}: {e}")
        
        return jsonify({
            'success': True,
            'message': f'Đã gửi {success_count} tin nhắn thành công, {error_count} tin nhắn thất bại',
            'results': results,
            'success_count': success_count,
            'error_count': error_count
        })
        
    except Exception as e:
        logger.error(f"Bulk SMS error: {e}")
        return jsonify({'success': False, 'message': f'Lỗi gửi SMS hàng loạt: {str(e)}'}), 500

@app.route('/status')
def status():
    """Trang trạng thái hệ thống"""
    twilio_status = "Connected" if client else "Disconnected"
    return render_template('status.html', twilio_status=twilio_status)

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

if __name__ == '__main__':
    # Check if required environment variables are set
    required_vars = ['TWILIO_ACCOUNT_SID', 'TWILIO_AUTH_TOKEN', 'TWILIO_PHONE_NUMBER']
    missing_vars = [var for var in required_vars if not app.config.get(var)]
    
    if missing_vars:
        logger.warning(f"Missing environment variables: {', '.join(missing_vars)}")
        logger.warning("Please set up your .env file with Twilio credentials")
    
    app.run(debug=app.config['DEBUG'], host='0.0.0.0', port=5000)
