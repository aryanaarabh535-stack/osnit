import asyncio
from sources import phndir, calltracer, truecaller, prefix
from database import cache_get, cache_set

async def lookup_number(number: str):
    digits = "".join(filter(str.isdigit, number))
    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]
    if len(digits) != 10 or digits[0] not in "6789":
        return None, "invalid"

    cached = await cache_get(digits)
    if cached:
        return cached, "cache"

    prefix_data = await prefix.lookup_prefix(digits)
    tasks = [
        phndir.lookup(digits),
        calltracer.lookup(digits),
        truecaller.lookup(digits),
    ]
    results = await asyncio.gather(*tasks, return_exceptions=True)

    merged = {}
    if prefix_data:
        merged.update(prefix_data)
    for r in results:
        if isinstance(r, dict):
            for k, v in r.items():
                if v and not merged.get(k):
                    merged[k] = v

    if not merged:
        return None, "not_found"

    await cache_set(digits, merged)
    return merged, "fresh"
