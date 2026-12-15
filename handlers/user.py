import time
from pyrogram import Client, filters
from pyrogram.enums import ParseMode
from pyrogram.types import Message, CallbackQuery
from config import FORCE_SUB_CHANNELS, RATE_LIMIT_SECONDS
from database import ensure_user, is_banned, bump_query
from sources.aggregator import lookup_number
from keyboards import result_keyboard, force_sub_keyboard, back_keyboard

_last_lookup = {}


async def check_sub(client, user_id):
    if not FORCE_SUB_CHANNELS:
        return True
    for ch in FORCE_SUB_CHANNELS:
        try:
            member = await client.get_chat_member(ch, user_id)
            if member.status in ("left", "kicked", "banned"):
                return False
        except Exception:
            return False
    return True


def format_result(number, data):
    lines = [f"**OSINT — {number}**", ""]
    labels = {
        "name": "Name", "carrier": "Carrier", "operator": "Operator",
        "circle": "Circle", "location": "Location", "state": "State",
        "gender": "Gender", "score": "Truecaller Score",
    }
    for key, label in labels.items():
        if data.get(key):
            lines.append(f"{label}: `{data[key]}`")
    if len(lines) == 2:
        lines.append("No public data found. Only offline prefix data available.")
    return "\n".join(lines)


@Client.on_message(filters.private & filters.text & ~filters.regex(r"^/"))
async def handle_number(client: Client, message: Message):
    uid = message.from_user.id
    await ensure_user(uid, message.from_user.username or "")

    if await is_banned(uid):
        return await message.reply("You are banned.")

    if not await check_sub(client, uid):
        return await message.reply(
            "Join the required channels first.",
            reply_markup=force_sub_keyboard(FORCE_SUB_CHANNELS),
        )

    now = time.time()
    last = _last_lookup.get(uid, 0)
    if now - last < RATE_LIMIT_SECONDS:
        return await message.reply(
            f"Wait {int(RATE_LIMIT_SECONDS - (now - last))}s."
        )
    _last_lookup[uid] = now

    raw = message.text.strip()
    digits = "".join(filter(str.isdigit, raw))
    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]

    if len(digits) != 10 or digits[0] not in "6789":
        return await message.reply(
            "Send a valid 10-digit Indian mobile number starting with 6–9.\n"
            "Example: `9876543210`",
            parse_mode=ParseMode.MARKDOWN,
        )

    msg = await message.reply(
        f"Looking up `{digits}`...",
        parse_mode=ParseMode.MARKDOWN,
    )

    data, status = await lookup_number(digits)

    if status == "invalid":
        return await msg.edit("Invalid number format.")

    if status == "not_found":
        return await msg.edit(
            "No public data found for this number.",
            reply_markup=result_keyboard(digits),
        )

    await bump_query()
    await msg.edit(
        format_result(digits, data),
        parse_mode=ParseMode.MARKDOWN,
        reply_markup=result_keyboard(digits, has_name=bool(data.get("name"))),
    )


@Client.on_callback_query(filters.regex("^new_lookup$"))
async def new_lookup(client, cb: CallbackQuery):
    await cb.message.edit("Send the next number.")
    await cb.answer()


@Client.on_callback_query(filters.regex("^check_sub$"))
async def check_sub_cb(client, cb: CallbackQuery):
    if await check_sub(client, cb.from_user.id):
        await cb.message.edit("Verified. Send a number.")
    else:
        await cb.answer("You haven't joined all channels.", show_alert=True)