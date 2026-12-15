from truecallerpy import search_phonenumber
from config import TRUECALLER_SESSION

async def lookup(number: str, installation_id: str = None):
    sid = installation_id or TRUECALLER_SESSION
    if not sid:
        return None
    digits = "".join(filter(str.isdigit, number))[-10:]
    try:
        data = await search_phonenumber(f"+91{digits}", "IN", sid)
        if not data:
            return None
        d = data.get("data", [{}])[0]
        return {
            "name": d.get("name"),
            "carrier": d.get("phones", [{}])[0].get("carrier"),
            "gender": d.get("gender"),
            "score": d.get("score"),
        }
    except Exception:
        return None
