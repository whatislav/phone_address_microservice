from src.phone.constants import PHONE_KEY_PREFIX


def build_phone_key(phone: str) -> str:
    """Build a Redis key for a phone-address pair."""
    return f"{PHONE_KEY_PREFIX}{phone}"

