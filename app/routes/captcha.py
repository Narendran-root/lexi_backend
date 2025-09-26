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

# ---------------- New POST endpoint: solve captcha ----------------
@router.post("/solve")
async def solve_captcha(data: dict = Body(...)):
    """
    Solve captcha from base64 image and return the value + token.
    Expects JSON body:
    {
        "captcha_base64": "...",
        "captcha_token": "..."
    }
    """
    captcha_base64 = data.get("captcha_base64")
    captcha_token = data.get("captcha_token")

    if not captcha_base64 or not captcha_token:
        return {"error": True, "message": "captcha_base64 and captcha_token are required."}

    # Decode base64 image
    image_bytes = base64.b64decode(captcha_base64)
    image = Image.open(BytesIO(image_bytes))

    # OCR
    captcha_value = pytesseract.image_to_string(image).strip()

    return {
        "captcha_value": captcha_value,
        "captcha_token": captcha_token
    }
