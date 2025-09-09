#!/usr/bin/env python3
"""
SMS Service - Main Application
Ứng dụng gửi và nhận SMS sử dụng Twilio API
"""

import sys
import argparse
import logging
from flask import Flask, request, jsonify, render_template_string
from sms_sender import SMSSender
from webhook import app as webhook_app
from config import Config

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create main Flask app
app = Flask(__name__)

# HTML template for web interface
WEB_INTERFACE_TEMPLATE = """
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SMS Service - Twilio</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 800px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
            overflow: hidden;
        }
        
        .header {
            background: #667eea;
            color: white;
            padding: 30px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5rem;
            margin-bottom: 10px;
        }
        
        .header p {
            font-size: 1.1rem;
            opacity: 0.9;
        }
        
        .content {
            padding: 40px;
        }
        
        .form-group {
            margin-bottom: 20px;
        }
        
        .form-group label {
            display: block;
            margin-bottom: 8px;
            font-weight: 600;
            color: #333;
        }
        
        .form-group input,
        .form-group textarea {
            width: 100%;
            padding: 12px;
            border: 2px solid #e1e5e9;
            border-radius: 8px;
            font-size: 16px;
            transition: border-color 0.3s ease;
        }
        
        .form-group input:focus,
        .form-group textarea:focus {
            outline: none;
            border-color: #667eea;
        }
        
        .form-group textarea {
            resize: vertical;
            min-height: 100px;
        }
        
        .btn {
            background: #667eea;
            color: white;
            padding: 12px 30px;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: background 0.3s ease;
        }
        
        .btn:hover {
            background: #5a6fd8;
        }
        
        .btn-secondary {
            background: #6c757d;
        }
        
        .btn-secondary:hover {
            background: #5a6268;
        }
        
        .result {
            margin-top: 20px;
            padding: 15px;
            border-radius: 8px;
            display: none;
        }
        
        .result.success {
            background: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        
        .result.error {
            background: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }
        
        .stats {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-top: 30px;
        }
        
        .stat-card {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
        }
        
        .stat-card h3 {
            color: #667eea;
            font-size: 2rem;
            margin-bottom: 5px;
        }
        
        .stat-card p {
            color: #666;
        }
        
        .tabs {
            display: flex;
            margin-bottom: 20px;
            border-bottom: 2px solid #e1e5e9;
        }
        
        .tab {
            padding: 10px 20px;
            cursor: pointer;
            border-bottom: 2px solid transparent;
            transition: all 0.3s ease;
        }
        
        .tab.active {
            color: #667eea;
            border-bottom-color: #667eea;
        }
        
        .tab-content {
            display: none;
        }
        
        .tab-content.active {
            display: block;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📱 SMS Service</h1>
            <p>Gửi và quản lý tin nhắn SMS với Twilio</p>
        </div>
        
        <div class="content">
            <div class="tabs">
                <div class="tab active" onclick="showTab('send')">Gửi SMS</div>
                <div class="tab" onclick="showTab('bulk')">Gửi Hàng Loạt</div>
                <div class="tab" onclick="showTab('status')">Kiểm Tra Trạng Thái</div>
            </div>
            
            <!-- Send Single SMS Tab -->
            <div id="send" class="tab-content active">
                <h2>Gửi SMS Đơn</h2>
                <form id="smsForm">
                    <div class="form-group">
                        <label for="phone">Số điện thoại:</label>
                        <input type="tel" id="phone" name="phone" placeholder="+84123456789" required>
                    </div>
                    <div class="form-group">
                        <label for="message">Nội dung tin nhắn:</label>
                        <textarea id="message" name="message" placeholder="Nhập nội dung tin nhắn..." required></textarea>
                    </div>
                    <button type="submit" class="btn">Gửi SMS</button>
                </form>
            </div>
            
            <!-- Bulk SMS Tab -->
            <div id="bulk" class="tab-content">
                <h2>Gửi SMS Hàng Loạt</h2>
                <form id="bulkForm">
                    <div class="form-group">
                        <label for="phones">Danh sách số điện thoại (mỗi số một dòng):</label>
                        <textarea id="phones" name="phones" placeholder="+84123456789&#10;+84987654321&#10;+84111111111" required></textarea>
                    </div>
                    <div class="form-group">
                        <label for="bulkMessage">Nội dung tin nhắn:</label>
                        <textarea id="bulkMessage" name="message" placeholder="Nhập nội dung tin nhắn..." required></textarea>
                    </div>
                    <button type="submit" class="btn">Gửi Hàng Loạt</button>
                </form>
            </div>
            
            <!-- Status Check Tab -->
            <div id="status" class="tab-content">
                <h2>Kiểm Tra Trạng Thái</h2>
                <form id="statusForm">
                    <div class="form-group">
                        <label for="messageSid">Message SID:</label>
                        <input type="text" id="messageSid" name="messageSid" placeholder="SM1234567890abcdef..." required>
                    </div>
                    <button type="submit" class="btn">Kiểm Tra</button>
                </form>
            </div>
            
            <div id="result" class="result"></div>
            
            <div class="stats">
                <div class="stat-card">
                    <h3 id="accountBalance">-</h3>
                    <p>Số dư tài khoản</p>
                </div>
                <div class="stat-card">
                    <h3 id="sentCount">0</h3>
                    <p>SMS đã gửi</p>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        let sentCount = 0;
        
        function showTab(tabName) {
            // Hide all tab contents
            document.querySelectorAll('.tab-content').forEach(tab => {
                tab.classList.remove('active');
            });
            
            // Remove active class from all tabs
            document.querySelectorAll('.tab').forEach(tab => {
                tab.classList.remove('active');
            });
            
            // Show selected tab content
            document.getElementById(tabName).classList.add('active');
            
            // Add active class to clicked tab
            event.target.classList.add('active');
        }
        
        function showResult(message, isError = false) {
            const resultDiv = document.getElementById('result');
            resultDiv.textContent = message;
            resultDiv.className = 'result ' + (isError ? 'error' : 'success');
            resultDiv.style.display = 'block';
        }
        
        // Send single SMS
        document.getElementById('smsForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const formData = new FormData(e.target);
            const data = Object.fromEntries(formData);
            
            try {
                const response = await fetch('/api/send-sms', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify(data)
                });
                
                const result = await response.json();
                
                if (result.success) {
                    showResult(`SMS đã gửi thành công! SID: ${result.message_sid}`);
                    sentCount++;
                    document.getElementById('sentCount').textContent = sentCount;
                } else {
                    showResult(`Lỗi: ${result.error}`, true);
                }
            } catch (error) {
                showResult(`Lỗi kết nối: ${error.message}`, true);
            }
        });
        
        // Send bulk SMS
        document.getElementById('bulkForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const formData = new FormData(e.target);
            const phones = formData.get('phones').split('\n').filter(phone => phone.trim());
            const message = formData.get('message');
            
            try {
                const response = await fetch('/api/send-bulk-sms', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        recipients: phones,
                        message: message
                    })
                });
                
                const result = await response.json();
                showResult(`Gửi hàng loạt hoàn thành: ${result.successful}/${result.total} thành công, ${result.failed} thất bại`);
                sentCount += result.successful;
                document.getElementById('sentCount').textContent = sentCount;
            } catch (error) {
                showResult(`Lỗi kết nối: ${error.message}`, true);
            }
        });
        
        // Check message status
        document.getElementById('statusForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const formData = new FormData(e.target);
            const messageSid = formData.get('messageSid');
            
            try {
                const response = await fetch(`/api/message-status/${messageSid}`);
                const result = await response.json();
                
                if (result.success) {
                    showResult(`Trạng thái: ${result.status}, Ngày tạo: ${result.date_created}`);
                } else {
                    showResult(`Lỗi: ${result.error}`, true);
                }
            } catch (error) {
                showResult(`Lỗi kết nối: ${error.message}`, true);
            }
        });
        
        // Load account balance on page load
        window.addEventListener('load', async () => {
            try {
                const response = await fetch('/api/account-balance');
                const result = await response.json();
                
                if (result.success) {
                    document.getElementById('accountBalance').textContent = result.balance + ' ' + result.currency;
                }
            } catch (error) {
                console.error('Error loading account balance:', error);
            }
        });
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    """Home page with web interface"""
    return render_template_string(WEB_INTERFACE_TEMPLATE)

@app.route('/api/send-sms', methods=['POST'])
def send_sms():
    """API endpoint to send single SMS"""
    try:
        data = request.get_json()
        phone = data.get('phone')
        message = data.get('message')
        
        if not phone or not message:
            return jsonify({'success': False, 'error': 'Phone number and message are required'}), 400
        
        sender = SMSSender()
        result = sender.send_sms(phone, message)
        
        return jsonify(result)
        
    except Exception as e:
        logger.error(f"Error in send_sms API: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/send-bulk-sms', methods=['POST'])
def send_bulk_sms():
    """API endpoint to send bulk SMS"""
    try:
        data = request.get_json()
        recipients = data.get('recipients', [])
        message = data.get('message')
        
        if not recipients or not message:
            return jsonify({'success': False, 'error': 'Recipients and message are required'}), 400
        
        sender = SMSSender()
        result = sender.send_bulk_sms(recipients, message)
        
        return jsonify(result)
        
    except Exception as e:
        logger.error(f"Error in send_bulk_sms API: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/message-status/<message_sid>')
def get_message_status(message_sid):
    """API endpoint to get message status"""
    try:
        sender = SMSSender()
        result = sender.get_message_status(message_sid)
        
        return jsonify(result)
        
    except Exception as e:
        logger.error(f"Error in get_message_status API: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/account-balance')
def get_account_balance():
    """API endpoint to get account balance"""
    try:
        sender = SMSSender()
        result = sender.get_account_balance()
        
        return jsonify(result)
        
    except Exception as e:
        logger.error(f"Error in get_account_balance API: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

def main():
    """Main function to run the application"""
    parser = argparse.ArgumentParser(description='SMS Service with Twilio')
    parser.add_argument('--mode', choices=['web', 'webhook', 'cli'], default='web',
                       help='Run mode: web interface, webhook server, or CLI')
    parser.add_argument('--port', type=int, default=Config.FLASK_PORT,
                       help='Port to run the server on')
    parser.add_argument('--debug', action='store_true',
                       help='Run in debug mode')
    
    args = parser.parse_args()
    
    try:
        Config.validate_config()
        
        if args.mode == 'web':
            logger.info(f"Starting SMS web interface on port {args.port}")
            app.run(host='0.0.0.0', port=args.port, debug=args.debug)
            
        elif args.mode == 'webhook':
            logger.info(f"Starting SMS webhook server on port {args.port}")
            webhook_app.run(host='0.0.0.0', port=args.port, debug=args.debug)
            
        elif args.mode == 'cli':
            logger.info("Running in CLI mode")
            # Example CLI usage
            sender = SMSSender()
            
            # Test sending SMS
            phone = input("Enter phone number: ")
            message = input("Enter message: ")
            
            result = sender.send_sms(phone, message)
            print(f"Result: {result}")
            
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        logger.error("Please check your .env file and ensure all required variables are set")
        sys.exit(1)
    except KeyboardInterrupt:
        logger.info("Application stopped by user")
    except Exception as e:
        logger.error(f"Application error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
