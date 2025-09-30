from fastapi import APIRouter, Response, Body
import httpx
import base64
from io import BytesIO
from PIL import Image
import pytesseract


BASE = "https://e-jagriti.gov.in"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "X-Requested-With": "XMLHttpRequest",
    "Origin": BASE,
    "Referer": f"{BASE}/advance-case-search",
    "Connection": "keep-alive",
}

router = APIRouter(prefix="/captcha", tags=["Captcha"])



# ---------------- Serve image directly ----------------
@router.get("/image/{token}")
async def captcha_image(token: str):
    async with httpx.AsyncClient(headers=HEADERS, timeout=30.0) as client:
        await client.get(f"{BASE}/advance-case-search")
        r = await client.get(f"{BASE}/services/user/auth/v2/generateCaptcha")
        r.raise_for_status()
        data = r.json()

    captcha_base64 = data.get("data")
    if not captcha_base64:
        return Response(content="Captcha not found", status_code=500)

    image_bytes = base64.b64decode(captcha_base64)
    return Response(content=image_bytes, media_type="image/png")


