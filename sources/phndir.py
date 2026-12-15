import aiohttp
from config import PHNDIR_API, OSINT_FALLBACK

async def lookup(number: str):
    digits = "".join(filter(str.isdigit, number))[-10:]
    result = {}

    for url in filter(None, [PHNDIR_API, OSINT_FALLBACK]):
        try:
            async with aiohttp.ClientSession() as s:
                async with s.get(url + digits, timeout=15) as r:
                    if r.status != 200:
                        continue
                    data = await r.json()
                    # phndir-style keys
                    if data.get("name"):
                        result["name"] = data["name"]
                    if data.get("location"):
                        result["location"] = data["location"]
                    if data.get("carrier"):
                        result["carrier"] = data["carrier"]
                    if data.get("results"):
                        first = data["results"][0]
                        for k in ("name", "location", "carrier", "circle"):
                            if first.get(k):
                                result[k] = first[k]
                    if result:
                        break
        except Exception:
            continue

    return result or None
