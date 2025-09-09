from flask import Flask, request, Response
from twilio.twiml.messaging_response import MessagingResponse
from twilio.request_validator import RequestValidator
from config import Config
import logging
import json

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

class SMSWebhook:
    def __init__(self):
        """Initialize SMS webhook handler"""
        self.validator = RequestValidator(Config.TWILIO_AUTH_TOKEN)
        
    def validate_twilio_request(self, request):
        """
        Validate that the request is from Twilio
        
        Args:
            request: Flask request object
            
        Returns:
            bool: True if valid Twilio request
        """
        try:
            # Get the Twilio signature from headers
            twilio_signature = request.headers.get('X-Twilio-Signature', '')
            
            # Validate the request
            is_valid = self.validator.validate(
                request.url,
                request.form,
                twilio_signature
            )
            
            if not is_valid:
                logger.warning("Invalid Twilio request signature")
            
            return is_valid
        except Exception as e:
            logger.error(f"Error validating Twilio request: {e}")
            return False

    def process_incoming_sms(self, request):
        """
        Process incoming SMS message
        
        Args:
            request: Flask request object
            
        Returns:
            str: TwiML response
        """
        try:
            # Get message details from Twilio
            from_number = request.form.get('From', '')
            to_number = request.form.get('To', '')
            message_body = request.form.get('Body', '')
            message_sid = request.form.get('MessageSid', '')
            
            logger.info(f"Received SMS from {from_number}: {message_body}")
            
            # Create TwiML response
            response = MessagingResponse()
            
            # Process the message and generate response
            reply_message = self.generate_reply(message_body, from_number)
            
            # Add reply message to response
            response.message(reply_message)
            
            # Log the response
            logger.info(f"Replying to {from_number}: {reply_message}")
            
            return str(response)
            
        except Exception as e:
            logger.error(f"Error processing incoming SMS: {e}")
            # Return error response
            response = MessagingResponse()
            response.message("Sorry, there was an error processing your message.")
            return str(response)

    def generate_reply(self, message_body, from_number):
        """
        Generate reply message based on incoming message
        
        Args:
            message_body (str): Incoming message content
            from_number (str): Sender's phone number
            
        Returns:
            str: Reply message
        """
        message_lower = message_body.lower().strip()
        
        # Simple keyword-based responses
        if any(word in message_lower for word in ['hello', 'hi', 'hey', 'chào', 'xin chào']):
            return f"Xin chào! Cảm ơn bạn đã liên hệ. Chúng tôi sẽ phản hồi sớm nhất có thể."
        
        elif any(word in message_lower for word in ['help', 'giúp', 'hỗ trợ']):
            return "Để được hỗ trợ, vui lòng gửi:\n- 'INFO' để xem thông tin\n- 'PRICE' để xem giá\n- 'CONTACT' để liên hệ"
        
        elif any(word in message_lower for word in ['info', 'thông tin']):
            return "SMS Service - Dịch vụ tin nhắn SMS chuyên nghiệp\n- Gửi SMS hàng loạt\n- Báo cáo chi tiết\n- Hỗ trợ 24/7"
        
        elif any(word in message_lower for word in ['price', 'giá', 'cost']):
            return "Bảng giá SMS:\n- Gói cơ bản: 1000 SMS/tháng\n- Gói doanh nghiệp: 10,000 SMS/tháng\n- Gói không giới hạn: Liên hệ để biết thêm"
        
        elif any(word in message_lower for word in ['contact', 'liên hệ']):
            return "Liên hệ với chúng tôi:\n- Email: support@sms.com\n- Hotline: 1900-xxxx\n- Website: www.sms.com"
        
        elif any(word in message_lower for word in ['stop', 'dừng', 'unsubscribe']):
            return "Bạn đã yêu cầu dừng nhận tin nhắn. Chúng tôi sẽ không gửi tin nhắn quảng cáo nữa."
        
        else:
            return f"Cảm ơn bạn đã gửi tin nhắn: '{message_body}'. Chúng tôi sẽ xem xét và phản hồi sớm nhất có thể."

# Initialize webhook handler
webhook_handler = SMSWebhook()

@app.route('/sms', methods=['POST'])
def handle_sms():
    """
    Handle incoming SMS webhook from Twilio
    """
    try:
        # Validate request (optional for development, recommended for production)
        if Config.FLASK_DEBUG:
            logger.info("Skipping Twilio signature validation in debug mode")
        else:
            if not webhook_handler.validate_twilio_request(request):
                return Response("Unauthorized", status=401)
        
        # Process the incoming SMS
        twiml_response = webhook_handler.process_incoming_sms(request)
        
        return Response(twiml_response, mimetype='text/xml')
        
    except Exception as e:
        logger.error(f"Error in SMS webhook: {e}")
        return Response("Internal Server Error", status=500)

@app.route('/webhook/status', methods=['POST'])
def handle_status_callback():
    """
    Handle SMS status callbacks from Twilio
    """
    try:
        message_sid = request.form.get('MessageSid', '')
        message_status = request.form.get('MessageStatus', '')
        error_code = request.form.get('ErrorCode', '')
        
        logger.info(f"Message {message_sid} status: {message_status}")
        if error_code:
            logger.warning(f"Message {message_sid} error code: {error_code}")
        
        return Response("OK", status=200)
        
    except Exception as e:
        logger.error(f"Error in status callback: {e}")
        return Response("Internal Server Error", status=500)

@app.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint
    """
    return {
        'status': 'healthy',
        'service': 'SMS Webhook',
        'version': '1.0.0'
    }

@app.route('/', methods=['GET'])
def home():
    """
    Home endpoint with basic information
    """
    return {
        'message': 'SMS Webhook Service',
        'endpoints': {
            'sms_webhook': '/sms',
            'status_callback': '/webhook/status',
            'health_check': '/health'
        },
        'instructions': 'Configure your Twilio phone number webhook to point to this server'
    }

if __name__ == '__main__':
    try:
        Config.validate_config()
        logger.info(f"Starting SMS webhook server on port {Config.FLASK_PORT}")
        app.run(
            host='0.0.0.0',
            port=Config.FLASK_PORT,
            debug=Config.FLASK_DEBUG
        )
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        logger.error("Please check your .env file and ensure all required variables are set")
    except Exception as e:
        logger.error(f"Failed to start webhook server: {e}")
