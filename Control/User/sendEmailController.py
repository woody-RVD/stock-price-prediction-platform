import random
import requests
import config
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

class sendEmailController:
    def __init__(self):
        pass

    def send_Notification(self, email,bodyContent):
        subject = "Notification from Stock4me"
        body = f"{bodyContent}"
        from_email = "notification@stockforecast4.me"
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
            requests.post(url, json=data, headers=headers)
        except Exception as e:
            raise Exception(f"Failed to send email: {e}")
