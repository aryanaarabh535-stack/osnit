import aiohttp
from bs4 import BeautifulSoup

CALLTRACER_URL = "https://calltracer.in"

async def lookup(number: str):
    digits = "".join(filter(str.isdigit, number))[-10:]
    headers = {"User-Agent": "Mozilla/5.0 (Linux; Android 10)"}
    try:
        async with aiohttp.ClientSession(headers=headers) as s:
            async with s.get(CALLTRACER_URL, timeout=10) as r:
                html = await r.text()
            soup = BeautifulSoup(html, "lxml")
            # The site serves a form; submit number via GET
            async with s.get(f"{CALLTRACER_URL}/?number={digits}", timeout=15) as r2:
                page = await r2.text()
            soup2 = BeautifulSoup(page, "lxml")
            text = soup2.get_text(" ", strip=True)
            out = {}
            # Heuristic extraction — adjust selectors as site changes
            for label in ("Name", "Owner", "SIM", "State", "Location"):
                idx = text.lower().find(label.lower())
                if idx != -1:
                    snippet = text[idx: idx + 120].split("  ")[0]
                    out[label.lower()] = snippet.split(":", 1)[-1].strip()[:80]
            return out or None
    except Exception:
        return None
