import hashlib
import hmac
import os

# Use a server-side secret for hashing refresh tokens
REFRESH_TOKEN_SECRET = os.getenv("JWT_REFRESH_SECRET_KEY")

def hash_token(token: str) -> str:
    """Return HMAC-SHA256 hash of the given token."""
    return hmac.new(
        REFRESH_TOKEN_SECRET.encode(),
        token.encode(),
        hashlib.sha256
    ).hexdigest()
