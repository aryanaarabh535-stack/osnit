from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def result_keyboard(number: str, has_name: bool = False):
    rows = []
    # Contact actions — Pbail-kali style
    rows.append([
        InlineKeyboardButton("WhatsApp", url=f"https://wa.me/91{number}"),
        InlineKeyboardButton("Telegram", url=f"tg://user?id=0"),
    ])
    rows.append([
        InlineKeyboardButton("Call", url=f"tel:+91{number}"),
        InlineKeyboardButton("SMS", url=f"sms:+91{number}"),
    ])
    # Source actions
    rows.append([
        InlineKeyboardButton("Google", url=f"https://www.google.com/search?q=%2B91{number}"),
        InlineKeyboardButton("Truecaller", url=f"https://www.truecaller.com/search/in/{number}"),
    ])
    # Re-lookup / new number
    rows.append([
        InlineKeyboardButton("New Lookup", callback_data="new_lookup"),
    ])
    return InlineKeyboardMarkup(rows)

def back_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Back", callback_data="back_menu")]
    ])

def force_sub_keyboard(channels):
    rows = []
    for ch in channels:
        rows.append([InlineKeyboardButton(f"Join {ch}", url=f"https://t.me/{ch.lstrip('@')}")])
    rows.append([InlineKeyboardButton("I've Joined", callback_data="check_sub")])
    return InlineKeyboardMarkup(rows)

def admin_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Stats", callback_data="admin_stats")],
        [InlineKeyboardButton("Broadcast", callback_data="admin_broadcast")],
        [InlineKeyboardButton("User Lookup", callback_data="admin_user")],
    ])
