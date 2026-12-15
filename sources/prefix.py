import json, subprocess, asyncio

_PREFIX_MAP = None

async def _load_map():
    global _PREFIX_MAP
    if _PREFIX_MAP is not None:
        return _PREFIX_MAP
    try:
        out = subprocess.check_output(
            ["node", "-e",
             "const p=require('phone-number-circle-locator');"
             "const fs=require('fs');"
             "fs.writeFileSync('/tmp/prefixes.json', JSON.stringify(p._allPrefixes||{}))"],
            stderr=subprocess.DEVNULL,
        )
        with open("/tmp/prefixes.json") as f:
            _PREFIX_MAP = json.load(f)
    except Exception:
        _PREFIX_MAP = {}
    return _PREFIX_MAP

async def lookup_prefix(number: str):
    digits = "".join(filter(str.isdigit, number))
    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]
    if len(digits) != 10 or digits[0] not in "6789":
        return None
    prefix = digits[:4]
    m = await _load_map()
    entry = m.get(prefix)
    if entry:
        return {"operator": entry.get("operator"), "circle": entry.get("circle")}
    # Python fallback for common prefixes
    fallback = {
        "9900": ("Airtel", "Karnataka"), "9910": ("Airtel", "Delhi"),
        "9920": ("Vodafone Idea", "Mumbai"), "9414": ("BSNL", "Punjab"),
        "7000": ("Reliance Jio", "West Bengal"), "8880": ("Reliance Jio", "Delhi"),
    }
    if prefix in fallback:
        return {"operator": fallback[prefix][0], "circle": fallback[prefix][1]}
    return None
