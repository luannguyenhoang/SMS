from twilio.rest import Client
from twilio.base.exceptions import TwilioException
from config import Config
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SMSSender:
    def __init__(self):
        """Initialize SMS sender with Twilio credentials"""
        try:
            Config.validate_config()
            self.client = Client(Config.TWILIO_ACCOUNT_SID, Config.TWILIO_AUTH_TOKEN)
            self.from_number = Config.TWILIO_PHONE_NUMBER
            logger.info("SMS Sender initialized successfully")
        except ValueError as e:
            logger.error(f"Configuration error: {e}")
            raise
        except Exception as e:
            logger.error(f"Failed to initialize SMS Sender: {e}")
            raise

    def send_sms(self, to_number, message_body):
        """
        Send SMS message to a phone number
        
        Args:
            to_number (str): Recipient phone number (e.g., '+1234567890')
            message_body (str): Message content to send
            
        Returns:
            dict: Response with success status and message details
        """
        try:
            # Validate phone number format
            if not to_number.startswith('+'):
                to_number = '+' + to_number.lstrip('+')
            
            # Send SMS
            message = self.client.messages.create(
                body=message_body,
                from_=self.from_number,
                to=to_number
            )
            
            logger.info(f"SMS sent successfully. SID: {message.sid}")
            
            return {
                'success': True,
                'message_sid': message.sid,
                'status': message.status,
                'to': message.to,
                'from': message.from_,
                'body': message.body,
                'date_created': message.date_created
            }
            
        except TwilioException as e:
            logger.error(f"Twilio error: {e}")
            return {
                'success': False,
                'error': str(e),
                'error_code': getattr(e, 'code', None)
            }
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return {
                'success': False,
                'error': str(e)
            }

    def send_bulk_sms(self, recipients, message_body):
        """
        Send SMS to multiple recipients
        
        Args:
            recipients (list): List of phone numbers
            message_body (str): Message content to send
            
        Returns:
            dict: Summary of sent messages
        """
        results = {
            'total': len(recipients),
            'successful': 0,
            'failed': 0,
            'details': []
        }
        
        for recipient in recipients:
            result = self.send_sms(recipient, message_body)
            results['details'].append({
                'recipient': recipient,
                'result': result
            })
            
            if result['success']:
                results['successful'] += 1
            else:
                results['failed'] += 1
        
        logger.info(f"Bulk SMS completed: {results['successful']} successful, {results['failed']} failed")
        return results

    def get_message_status(self, message_sid):
        """
        Get status of a sent message
        
        Args:
            message_sid (str): Message SID from Twilio
            
        Returns:
            dict: Message status information
        """
        try:
            message = self.client.messages(message_sid).fetch()
            return {
                'success': True,
                'message_sid': message.sid,
                'status': message.status,
                'to': message.to,
                'from': message.from_,
                'body': message.body,
                'date_created': message.date_created,
                'date_sent': message.date_sent,
                'error_code': message.error_code,
                'error_message': message.error_message
            }
        except TwilioException as e:
            logger.error(f"Error fetching message status: {e}")
            return {
                'success': False,
                'error': str(e)
            }

    def get_account_balance(self):
        """
        Get Twilio account balance
        
        Returns:
            dict: Account balance information
        """
        try:
            account = self.client.api.accounts(Config.TWILIO_ACCOUNT_SID).fetch()
            return {
                'success': True,
                'balance': account.balance,
                'currency': account.currency,
                'status': account.status
            }
        except TwilioException as e:
            logger.error(f"Error fetching account balance: {e}")
            return {
                'success': False,
                'error': str(e)
            }

# Example usage
if __name__ == "__main__":
    # Test SMS sending
    sender = SMSSender()
    
    # Send a test SMS (replace with actual phone number)
    test_result = sender.send_sms("+1234567890", "Hello from Twilio SMS API!")
    print(f"Test SMS result: {test_result}")
    
    # Check account balance
    balance = sender.get_account_balance()
    print(f"Account balance: {balance}")
