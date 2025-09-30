import httpx
from typing import List, Dict, Any, Optional

BASE = "https://e-jagriti.gov.in"

# Separate caches for lookups
_CACHE = {
    "states": None,
    "commissions": {},
    "judges": {},
    "categories": {},
}

# Normal search headers (no captcha needed)
HEADERS_NORMAL = {
    "Accept": "application/json",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

# Advanced search headers (captcha + AJAX)
HEADERS_ADV = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": f"{BASE}/advance-case-search",
    "X-Requested-With": "XMLHttpRequest",
    "Origin": BASE,
    "Connection": "keep-alive",
}

# ---------------- STATES (Normal GET) ----------------
async def get_states() -> List[Dict[str, Any]]:
    if _CACHE["states"]:
        return _CACHE["states"]

    url = f"{BASE}/services/report/report/getStateCommissionAndCircuitBench"
    async with httpx.AsyncClient(headers=HEADERS_NORMAL, timeout=30) as client:
        r = await client.get(url)
        r.raise_for_status()
        data = r.json()

    states = [{"id": s["commissionId"], "name": s["commissionNameEn"].strip()} for s in data.get("data", [])]
    _CACHE["states"] = states
    return states

# ---------------- COMMISSIONS (Normal GET) ----------------
async def get_commissions(state_id: int) -> List[Dict[str, Any]]:
    if state_id in _CACHE["commissions"]:
        return _CACHE["commissions"][state_id]

    url = f"{BASE}/services/report/report/getDistrictCommissionByCommissionId"
    async with httpx.AsyncClient(headers=HEADERS_NORMAL, timeout=30) as client:
        r = await client.get(url, params={"commissionId": state_id})
        r.raise_for_status()
        data = r.json()

    commissions = [{"id": c["commissionId"], "name": c["commissionNameEn"].strip()} for c in data.get("data", [])]
    _CACHE["commissions"][state_id] = commissions
    return commissions

# ---------------- CAPTCHA ----------------
async def generate_captcha() -> Dict[str, Any]:
    """
    Returns captcha token + image (base64 string).
    API user must render image and solve manually.
    """
    url = f"{BASE}/services/user/auth/v2/generateCaptcha"
    async with httpx.AsyncClient(headers=HEADERS_ADV, timeout=30) as client:
        r = await client.get(url)
        r.raise_for_status()
        data = r.json()
    return {
        "image_base64": data["data"],   
        "message": data["message"],
        "status": data["status"],
    }    

async def verify_captcha( captcha_value: str) -> dict:
    """
    Verifies if entered captcha value is correct.
    """
    url = f"{BASE}/services/user/auth/v2/verifyCaptcha"
    payload = { "captcha": captcha_value, "onlyVerifyCaptcha": False}
    async with httpx.AsyncClient(headers=HEADERS_ADV, timeout=30) as client:
        r = await client.post(url, json=payload)
        r.raise_for_status()
        data = r.json()
    return {
            
            "status": data.get("status"),
            "message": data.get("message"),
            "data": data.get("data")
        }

# ---------------- JUDGES (Advanced POST) ----------------
async def get_judges(commission_id: int) -> list[dict]:
    url = f"{BASE}/services/master/master/v2/getJudgeListForHearing"
    params = {"commissionId": commission_id, "activeStatus": True}

    async with httpx.AsyncClient(headers=HEADERS_NORMAL, timeout=30) as client:
        r = await client.post(url, params=params, json={})  # empty payload
        r.raise_for_status()
        data = r.json()


    judges = [{"id": j["judgeId"], "name": j.get("judgesNameEn") or j.get("judgeName")} for j in data.get("data", [])]
    _CACHE["judges"][commission_id] = judges
    return judges

# ---------------- CASE CATEGORIES (Advanced POST) ----------------
async def get_case_categories(captcha_value: str, captcha_token: str) -> List[Dict[str, Any]]:
    if _CACHE.get("categories"):
        return _CACHE["categories"]

    url = f"{BASE}/services/master/master/v2/caseCategory"
    payload = {
        "caseCategoryLevel": 1,
        "parentCaseCategoryId": 0,
        "captchaValue": captcha_value,
        "captchaToken": captcha_token,

       
    }

    async with httpx.AsyncClient(headers=HEADERS_ADV, timeout=30) as client:
        r = await client.post(url, json=payload)
        r.raise_for_status()
        data = r.json()

    categories = [{"id": c["caseCategoryId"], "name": c["caseCategoryNameEn"].strip()} for c in data.get("data", [])]
    _CACHE["categories"] = categories
    return categories

# ---------------- ADVANCED CASE SEARCH ----------------
async def search_cases(
    commission_id: int,
    search_type: int,
    search_value: str,
    captcha_value: str,
    captcha_token: str,
    from_date: str,
    to_date: str,
    page: int = 0,
    limit: int = 30,
    judge_id: Optional[int] = None,
    industry: Optional[str] = None
) -> List[Dict[str, Any]]:
    url = f"{BASE}/services/case/caseFilingService/v2/getCaseDetailsBySearchType"
    
    SEARCH_TYPE_MAP = {
    "case_no": 1,
    "complainant_respondent_name_en": 2,
    "respondent_name": 3,
    "complainant_advocate_name": 4,
    "respondent_advocate_name": 5,
    "industry_type": 6,
    "judge": 7
    }

    payload = {
        "commissionId": commission_id,
        "dateRequestType": 1,
        "fromDate": from_date,
        "toDate": to_date,
        "serchType": SEARCH_TYPE_MAP.get(search_type, 1),
        "serchTypeValue": search_value,
        "captchaValue": captcha_value,
        "captchaToken": captcha_token,
        "page": page,
        "size": limit,
       
   
    }
    if judge_id:
        payload["judgeId"] = judge_id

    async with httpx.AsyncClient(headers=HEADERS_ADV, timeout=30) as client:
        r = await client.post(url, json=payload)
        r.raise_for_status()
        data = r.json()

    return [
        {
            "case_number": c.get("caseNumber"),
            "stage": c.get("caseStageName"),
            "filing_date": c.get("caseFilingDate"),
            "complainant": c.get("complainantName"),
            "respondent": c.get("respondentName"),
            "complainant_advocate": c.get("complainantAdvocateName"),
            "respondent_advocate": c.get("respondentAdvocateName"),
            "document_link": c.get("documentLink"),
        }
        for c in data.get("data", [])
    ]
