from pyrogram import Client, filters
from pyrogram.enums import ParseMode
from pyrogram.types import Message
from config import OWNER_ID
from database import get_stats, all_user_ids, users
from keyboards import admin_keyboard


@Client.on_message(filters.command("admin") & filters.user(OWNER_ID))
async def admin_panel(client, message: Message):
    await message.reply("Admin panel:", reply_markup=admin_keyboard())


@Client.on_message(filters.command("stats") & filters.user(OWNER_ID))
async def stats(client, message: Message):
    s = await get_stats()
    await message.reply(
        f"**Stats**\nUsers: `{s['users']}`\nQueries: `{s['queries']}`",
        parse_mode=ParseMode.MARKDOWN,
    )


@Client.on_message(filters.command("broadcast") & filters.user(OWNER_ID))
async def broadcast(client, message: Message):
    parts = message.text.split(None, 1)
    if len(parts) < 2:
        return await message.reply("Usage: `/broadcast message`")
    sent = 0
    for uid in await all_user_ids():
        try:
            await client.send_message(uid, parts[1])
            sent += 1
        except Exception:
            pass
    await message.reply(f"Broadcast sent to {sent} users.")


@Client.on_message(filters.command("ban") & filters.user(OWNER_ID))
async def ban(client, message: Message):
    parts = message.text.split()
    if len(parts) < 2:
        return await message.reply("Usage: `/ban user_id`")
    uid = int(parts[1])
    await users.update_one({"_id": uid}, {"$set": {"banned": True}}, upsert=True)
    await message.reply(f"Banned {uid}.")


@Client.on_message(filters.command("unban") & filters.user(OWNER_ID))
async def unban(client, message: Message):
    parts = message.text.split()
    if len(parts) < 2:
        return await message.reply("Usage: `/unban user_id`")
    uid = int(parts[1])
    await users.update_one({"_id": uid}, {"$set": {"banned": False}})
    await message.reply(f"Unbanned {uid}.")