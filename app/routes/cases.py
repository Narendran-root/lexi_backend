from fastapi import APIRouter, Body, Query, HTTPException
from app.services.jagriti import (
    search_cases,
    get_states,
    get_commissions,
    get_case_categories,
    get_judges,
    generate_captcha,
    verify_captcha
)

router = APIRouter(prefix="/cases")

# ---------------- LOOKUPS (No Captcha Needed) ----------------
@router.get("/states")
async def states_list():
    return await get_states()

@router.get("/commissions/{state_id}")
async def commissions_list(state_id: int):
    return await get_commissions(state_id)

# ---------------- CAPTCHA ROUTES ----------------
@router.get("/captcha")
async def get_captcha():
    """Generates a new captcha (token + base64 image)"""
    return await generate_captcha()

@router.post("/captcha/verify")
async def verify_captcha_route(
    captcha_value: str = Body(...),
    #captcha_token: str = Body(...)
):
    """Verifies a captcha entered by user"""
    ok = await verify_captcha( captcha_value)
    return {"success": ok}

# ---------------- ADVANCED LOOKUPS (Captcha Needed) ----------------
@router.get("/judges")
async def judges_list(
    commission_id: int = Query(...),
    #captcha_value: str = Query(...),
    #captcha_token: str = Query(...)
  
):
    return await get_judges(commission_id)

@router.get("/case-categories")
async def case_categories_list(
    captcha_value: str = Query(...),
    captcha_token: str = Query(...)
   
):
    return await get_case_categories(captcha_value, captcha_token)

# ---------------- SEARCH HELPERS ----------------
async def _search_with_captcha(
    commission_id: int,
    search_type: int,
    search_value: str,
    from_date: str,
    to_date: str,
    captcha_value: str,
    captcha_token: str,
    judge_id: int = None,
    industry: str = None
):  
    
    
    return await search_cases(
        commission_id=commission_id,
        search_type=search_type,
        search_value=search_value,
        captcha_value=captcha_value,
        captcha_token=captcha_token,
        from_date=from_date,
        to_date=to_date,
        judge_id=judge_id,
        industry=industry
    )

# ---------------- SEARCH ENDPOINTS ----------------
@router.post("/by-case-number")
async def search_by_case_number(
    commission_id: int = Body(...),
    case_number: str = Body(...),
    from_date: str = Body(...),
    to_date: str = Body(...),
    captcha_value: str = Body(...),
    captcha_token: str = Body(...)
):
    return await _search_with_captcha(
        commission_id, "case_no", case_number, from_date, to_date, captcha_value, captcha_token
    )

@router.post("/by-complainant")
async def search_by_complainant(
    commission_id: int = Body(...),
    name: str = Body(...),
    from_date: str = Body(...),
    to_date: str = Body(...),
    captcha_value: str = Body(...),
    captcha_token: str = Body(...)
):
    return await _search_with_captcha(
        commission_id, "complainant_respondent_name_en", name, from_date, to_date,  captcha_value, captcha_token
    )

@router.post("/by-respondent")
async def search_by_respondent(
    commission_id: int = Body(...),
    name: str = Body(...),
    from_date: str = Body(...),
    to_date: str = Body(...),
    captcha_value: str = Body(...),
    captcha_token: str = Body(...)
):
    return await _search_with_captcha(
        commission_id, "respondent_name", name, from_date, to_date, captcha_value, captcha_token
    )

@router.post("/by-complainant-advocate")
async def search_by_complainant_advocate(
    commission_id: int = Body(...),
    name: str = Body(...),
    from_date: str = Body(...),
    to_date: str = Body(...),
    captcha_value: str = Body(...),
    captcha_token: str = Body(...)
):
    return await _search_with_captcha(
        commission_id, "complainant_advocate_name", name, from_date, to_date,  captcha_value, captcha_token
    )

@router.post("/by-respondent-advocate")
async def search_by_respondent_advocate(
    commission_id: int = Body(...),
    name: str = Body(...),
    from_date: str = Body(...),
    to_date: str = Body(...),
    captcha_value: str = Body(...),
    captcha_token: str = Body(...)
):
    return await _search_with_captcha(
        commission_id, "respondent_advocate_name", name, from_date, to_date,  captcha_value, captcha_token
    )

@router.post("/by-industry-type")
async def search_by_industry_type(
    commission_id: int = Body(...),
    industry: str = Body(...),
    from_date: str = Body(...),
    to_date: str = Body(...),
    captcha_value: str = Body(...),
    captcha_token: str = Body(...)
):
    return await _search_with_captcha(
        commission_id, "industry_type", industry, from_date, to_date, captcha_value, captcha_token
    )

@router.post("/by-judge")
async def search_by_judge(
    commission_id: int = Body(...),
    judge_id: int = Body(...),
    from_date: str = Body(...),
    to_date: str = Body(...),
    captcha_value: str = Body(...),
    captcha_token: str = Body(...)
):
    return await _search_with_captcha(
        commission_id, "judge", str(judge_id), from_date, to_date, captcha_value, captcha_token, judge_id
    )
