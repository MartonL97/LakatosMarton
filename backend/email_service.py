import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import logging
from dotenv import load_dotenv
from pathlib import Path

logger = logging.getLogger(__name__)

class EmailService:
    def __init__(self):
        # Load environment variables if not already loaded
        ROOT_DIR = Path(__file__).parent
        load_dotenv(ROOT_DIR / '.env')
        
        self.smtp_host = os.environ.get('SMTP_HOST', 'smtp.gmail.com')
        self.smtp_port = int(os.environ.get('SMTP_PORT', 587))
        self.smtp_username = os.environ.get('SMTP_USERNAME')
        self.smtp_password = os.environ.get('SMTP_PASSWORD')
        self.recipient_email = os.environ.get('RECIPIENT_EMAIL')

    def send_contact_email(self, name: str, email: str, subject: str, message: str) -> bool:
        """
        Send contact form email via Google SMTP
        """
        try:
            # Create message
            msg = MIMEMultipart('alternative')
            msg['Subject'] = f"New Contact Request: {subject}"
            msg['From'] = self.smtp_username
            msg['To'] = self.recipient_email
            msg['Reply-To'] = email

            # Create HTML email body
            html_body = f"""
            <html>
                <head>
                    <style>
                        body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                        .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
                        .header {{ background-color: #06b6d4; color: white; padding: 20px; border-radius: 5px 5px 0 0; }}
                        .content {{ background-color: #f9fafb; padding: 20px; border: 1px solid #e5e7eb; }}
                        .field {{ margin-bottom: 15px; }}
                        .label {{ font-weight: bold; color: #374151; }}
                        .value {{ color: #1f2937; margin-top: 5px; }}
                        .message-box {{ background-color: white; padding: 15px; border-left: 4px solid #06b6d4; margin-top: 10px; }}
                    </style>
                </head>
                <body>
                    <div class="container">
                        <div class="header">
                            <h2>New Contact Request from Portfolio</h2>
                        </div>
                        <div class="content">
                            <div class="field">
                                <div class="label">Name:</div>
                                <div class="value">{name}</div>
                            </div>
                            <div class="field">
                                <div class="label">Email:</div>
                                <div class="value"><a href="mailto:{email}">{email}</a></div>
                            </div>
                            <div class="field">
                                <div class="label">Subject:</div>
                                <div class="value">{subject}</div>
                            </div>
                            <div class="field">
                                <div class="label">Message:</div>
                                <div class="message-box">{message}</div>
                            </div>
                        </div>
                    </div>
                </body>
            </html>
            """

            # Attach HTML body
            html_part = MIMEText(html_body, 'html')
            msg.attach(html_part)

            # Connect to SMTP server and send email
            logger.info(f"Connecting to SMTP server {self.smtp_host}:{self.smtp_port}")
            with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
                server.starttls()
                logger.info("Starting TLS connection")
                server.login(self.smtp_username, self.smtp_password)
                logger.info("SMTP login successful")
                server.send_message(msg)
                logger.info(f"Email sent successfully to {self.recipient_email}")

            return True

        except Exception as e:
            logger.error(f"Failed to send email: {str(e)}")
            return False

email_service = EmailService()