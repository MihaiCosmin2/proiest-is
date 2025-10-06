# app/auth/firebase_verify.py
import firebase_admin
from firebase_admin import credentials, auth

# Initialize Firebase Admin once
cred = credentials.Certificate("app/firebase_service_account.json")
firebase_admin.initialize_app(cred)

async def verify_firebase_token(id_token: str):
    """
    Verifies a Firebase ID token sent from frontend and returns decoded user info.
    """
    try:
        decoded_token = auth.verify_id_token(id_token)
        return decoded_token
    except Exception as e:
        raise Exception(f"Invalid Firebase token: {e}")
