import os, json
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
API_ID = int(os.getenv("API_ID", "0") or "0")
API_HASH = os.getenv("API_HASH")
MONGO_URI = os.getenv("MONGO_URI")
OWNER_ID = int(os.getenv("OWNER_ID", "0") or "0")

PHNDIR_API = os.getenv("PHNDIR_API", "")
OSINT_FALLBACK = os.getenv("OSINT_FALLBACK", "")
TRUECALLER_SESSION = os.getenv("TRUECALLER_SESSION", "")

def _parse_channels(raw: str):
    raw = (raw or "").strip()
    if not raw:
        return []
    try:
        parsed = json.loads(raw)
        if isinstance(parsed, list):
            return parsed
        return []
    except json.JSONDecodeError:
        return [c.strip() for c in raw.split(",") if c.strip()]

FORCE_SUB_CHANNELS = _parse_channels(os.getenv("FORCE_SUB_CHANNELS", ""))

# Rate limit: seconds between lookups per user
RATE_LIMIT_SECONDS = 10