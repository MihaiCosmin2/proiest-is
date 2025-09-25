import hashlib
import hmac
import os
from user_agents import parse

# Use a server-side secret for hashing refresh tokens
REFRESH_TOKEN_SECRET = os.getenv("JWT_REFRESH_SECRET_KEY")

def hash_token(token: str) -> str:
    """Return HMAC-SHA256 hash of the given token."""
    return hmac.new(
        REFRESH_TOKEN_SECRET.encode(),
        token.encode(),
        hashlib.sha256
    ).hexdigest()



def parse_device_from_user_agent(ua_string: str) -> str:
    if not ua_string:
        return "Unknown Device"
    ua = parse(ua_string)
    return f"{ua.browser.family} on {ua.os.family}"