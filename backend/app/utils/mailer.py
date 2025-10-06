from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from fastapi.responses import JSONResponse
from fastapi.requests import Request
from pydantic import EmailStr, BaseModel
from typing import List
import os

conf = ConnectionConfig(
    MAIL_USERNAME = os.getenv("MAIL_USERNAME"),
    MAIL_PASSWORD = os.getenv("MAIL_PASSWORD"),
    MAIL_FROM = os.getenv("MAIL_USERNAME"),
    MAIL_PORT = os.getenv("MAIL_PORT"),
    MAIL_SERVER = os.getenv("MAIL_SERVER"),
    MAIL_TLS = True,
    MAIL_SSL = False,
    USE_CREDENTIALS = True
)

async def send_confirmation_email(email: str, token: str):
    link = f"http://localhost:8000/api/confirm/{token}"  # adjust for production
    html = f"""
    <h2>Welcome!</h2>
    <p>Please confirm your account by clicking the link below:</p>
    <a href="{link}">Confirm Account</a>
    """
    message = MessageSchema(
        subject="Confirm your account",
        recipients=[email],
        body=html,
        subtype="html"
    )
    fm = FastMail(conf)
    await fm.send_message(message)

