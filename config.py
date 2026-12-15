import os, json
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH")
MONGO_URI = os.getenv("MONGO_URI")
OWNER_ID = int(os.getenv("OWNER_ID", "0"))

PHNDIR_API = os.getenv("PHNDIR_API", "")
OSINT_FALLBACK = os.getenv("OSINT_FALLBACK", "")

FORCE_SUB_CHANNELS = json.loads(os.getenv("FORCE_SUB_CHANNELS", "[]"))

# Rate limit: seconds between lookups per user
RATE_LIMIT_SECONDS = 10
