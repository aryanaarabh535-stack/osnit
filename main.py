from pyrogram import Client
from config import BOT_TOKEN, API_ID, API_HASH

app = Client(
    "osint_bot",
    bot_token=BOT_TOKEN,
    api_id=API_ID,
    api_hash=API_HASH,
)

import handlers.user
import handlers.admin

if __name__ == "__main__":
    print("Bot starting...")
    app.run()
