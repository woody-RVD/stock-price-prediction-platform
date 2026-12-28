import random
import requests
import config
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from Entity.emailVerification import EmailVerification

class EmailVerificationController:
    def __init__(self):
        pass

    def send_verification_code(self, email):
        verification_code = random.randint(1000, 9999)
        subject = "Your Verification Code"
        body = f"Your verification code is {verification_code}"
        from_email = "verification@stockforecast4.me"
        api_key = config.BREVO_API_KEY

        url = 'https://api.brevo.com/v3/smtp/email'
        headers = {
            'accept': 'application/json',
            'api-key': api_key,
            'content-type': 'application/json'
        }
        data = {
            "sender": {
                "name": "Stock Forecast4me",
                "email": from_email
            },
            "to": [
                {
                    "email": email,
                    "name": "Recipient"
                }
            ],
            "subject": subject,
            "htmlContent": f"<html><body><p>{body}</p></body></html>"
        }

        try:
            response = requests.post(url, json=data, headers=headers)
            if response.status_code == 201:
                EmailVerification().insert_verify_code(email, verification_code)
                return f"Verification code sent to {email}"
            else:
                print(f"Failed to send email: {response.status_code}")
                print(response.json())
                raise Exception(f"Failed to send email: {response.status_code}")
        except Exception as e:
            raise Exception(f"Failed to send email: {e}")

    def verify_code(self, email, code):
        return EmailVerification().emailVerify(email, code)
