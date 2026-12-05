
import os
import smtplib

from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()


def send_otp_email(receiver_email: str, otp: str) -> None:
    sender_email = os.getenv("SMTP_EMAIL")
    app_password = os.getenv("SMTP_APP_PASSWORD")

    if not sender_email or not app_password:
        raise RuntimeError(
            "SMTP_EMAIL or SMTP_APP_PASSWORD is missing"
        )

    message = EmailMessage()
    message["Subject"] = "SendMail Password Reset OTP"
    message["From"] = sender_email
    message["To"] = receiver_email

    message.set_content(
        f"Your SendMail password-reset OTP is: {otp}\n\n"
        "This OTP expires in 10 minutes.\n"
        "If you did not request a password reset, ignore this email."
    )

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465,
        timeout=20,
    ) as smtp:
        smtp.login(sender_email, app_password)
        smtp.send_message(message)
