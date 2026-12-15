from motor.motor_asyncio import AsyncIOMotorClient
from config import MONGO_URI

client = AsyncIOMotorClient(MONGO_URI)
db = client.osintbot

users = db.users
lookups = db.lookups
stats = db.stats

async def ensure_user(user_id: int, username: str = ""):
    await users.update_one(
        {"_id": user_id},
        {"$setOnInsert": {"username": username, "credits": 0, "banned": False, "joined": __import__("datetime").datetime.utcnow()}},
        upsert=True,
    )

async def is_banned(user_id: int) -> bool:
    doc = await users.find_one({"_id": user_id})
    return bool(doc and doc.get("banned"))

async def cache_get(number: str):
    doc = await lookups.find_one({"_id": number})
    return doc.get("data") if doc else None

async def cache_set(number: str, data: dict):
    await lookups.update_one(
        {"_id": number},
        {"$set": {"data": data, "updated_at": __import__("datetime").datetime.utcnow()}},
        upsert=True,
    )

async def bump_query():
    await stats.update_one({"_id": "global"}, {"$inc": {"queries": 1}}, upsert=True)

async def get_stats():
    total_users = await users.count_documents({})
    doc = await stats.find_one({"_id": "global"}) or {}
    return {"users": total_users, "queries": doc.get("queries", 0)}

async def all_user_ids():
    return [doc["_id"] async for doc in users.find({}, {"_id": 1})]
