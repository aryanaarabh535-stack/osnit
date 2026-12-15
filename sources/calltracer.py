import re
import aiohttp
from bs4 import BeautifulSoup

CALLTRACER_URL = "https://calltracer.in"

PATTERN = re.compile(
    r"(Name|Owner|SIM|State|Location)\s*[:\-]\s*(.+?)(?=\s+(?:Name|Owner|SIM|State|Location)\s*[:\-]|$)",
    re.IGNORECASE,
)


async def lookup(number: str):
    digits = "".join(filter(str.isdigit, number))[-10:]
    headers = {"User-Agent": "Mozilla/5.0 (Linux; Android 10)"}
    try:
        async with aiohttp.ClientSession(headers=headers) as s:
            async with s.get(f"{CALLTRACER_URL}/?number={digits}", timeout=15) as r2:
                page = await r2.text()
            soup = BeautifulSoup(page, "lxml")
            text = soup.get_text(" ", strip=True)
            out = {}
            for match in PATTERN.finditer(text):
                key = match.group(1).lower()
                value = match.group(2).strip()[:80]
                if value:
                    out[key] = value
            return out or None
    except Exception:
        return None