import httpx
from datetime import date
from typing import List, Dict, Any
from app.models.requests import CaseSearchRequest

BASE = "https://e-jagriti.gov.in"
_CACHE = {"states": None, "commissions": {}}

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": f"{BASE}/advance-case-search",
    "X-Requested-With": "XMLHttpRequest",
    "Origin": BASE,
    "Connection": "keep-alive",
}

# ---------------- STATES / COMMISSIONS ----------------
async def get_states() -> List[Dict[str, Any]]:
    if _CACHE["states"]:
        return _CACHE["states"]
    async with httpx.AsyncClient(headers=HEADERS, timeout=30.0) as client:
        await client.get(f"{BASE}/advance-case-search")
        r = await client.get(f"{BASE}/services/report/report/getStateCommissionAndCircuitBench")
        r.raise_for_status()
        data = r.json()
    states = [{"id": s["commissionId"], "name": s["commissionNameEn"].strip()} for s in data.get("data", [])]
    _CACHE["states"] = states
    return states

async def get_commissions(state_id: int) -> List[Dict[str, Any]]:
    if state_id in _CACHE["commissions"]:
        return _CACHE["commissions"][state_id]
    async with httpx.AsyncClient(headers=HEADERS, timeout=30.0) as client:
        await client.get(f"{BASE}/advance-case-search")
        r = await client.get(f"{BASE}/services/report/report/getDistrictCommissionByCommissionId?commissionId={state_id}")
        r.raise_for_status()
        data = r.json()
    commissions = [{"id": d["commissionId"], "name": d["commissionNameEn"].strip()} for d in data.get("data", [])]
    _CACHE["commissions"][state_id] = commissions
    return commissions

# ---------------- CAPTCHA ----------------
async def generate_captcha() -> Dict[str, Any]:
    async with httpx.AsyncClient(headers=HEADERS, timeout=30.0) as client:
        await client.get(f"{BASE}/advance-case-search")
        r = await client.get(f"{BASE}/services/user/auth/v2/generateCaptcha")
        r.raise_for_status()
        data = r.json()
    
    base64_img = data.get("data")
    return {
        "message": data.get("message"),
        "status": data.get("status"),
        "captcha_base64": base64_img,
        "captcha_image_url": f"data:image/png;base64,{base64_img}"
    }

async def verify_captcha(captcha_value: str, captcha_token: str) -> Dict[str, Any]:
    payload = {"captchaValue": captcha_value, "captchaToken": captcha_token}
    async with httpx.AsyncClient(headers=HEADERS, timeout=30.0) as client:
        r = await client.post(f"{BASE}/services/user/auth/v2/verifycaptcha", json=payload)
        r.raise_for_status()
        return r.json()

# ---------------- CASE SEARCH ----------------
async def search_cases(req: CaseSearchRequest, captcha_value: str, captcha_token: str) -> List[Dict]:
    states = await get_states()
    commission_id = None
    for s in states:
        districts = await get_commissions(s["id"])
        for d in districts:
            if req.commission.strip().lower() == d["name"].lower():
                commission_id = d["id"]
                break
        if commission_id:
            break
    if not commission_id:
        raise ValueError(f"Unknown commission: {req.commission}")

    params = {
        "commissionTypeId": 3,
        "commissionId": commission_id,
        "filingDate1": "2025-01-01",
        "filingDate2": date.today().isoformat(),
        "complainant_respondent_name_en": req.search_value,
        "captchaValue": captcha_value,
        "captchaToken": captcha_token,
    }

    async with httpx.AsyncClient(headers=HEADERS, timeout=30.0) as client:
        await client.get(f"{BASE}/advance-case-search")
        r = await client.get(f"{BASE}/services/report/report/getCauseTitleListByCompany", params=params)
        r.raise_for_status()
        data = r.json()

    items = data.get("data", []) if isinstance(data, dict) else data
    results = []
    for it in items:
        results.append({
            "case_number": it.get("case_number"),
            "case_stage": it.get("case_stage_name"),
            "filing_date": it.get("case_filing_date"),
            "complainant": it.get("complainant_name"),
            "complainant_advocate": it.get("complainant_advocate_name"),
            "respondent": it.get("respondent_name"),
            "respondent_advocate": it.get("respondent_advocate_name"),
            "document_link": it.get("documentLink", ""),
        })
    return results
