from fastapi import APIRouter, Body
from app.models.requests import CaseSearchRequest
from app.services.jagriti import search_cases, generate_captcha

router = APIRouter(prefix="/cases")

@router.get("/captcha/generate")
async def captcha_generate():
    return await generate_captcha()

@router.post("/search")
async def case_search(req: CaseSearchRequest = Body(...), captcha_value: str = Body(...), captcha_token: str = Body(...)):
    return await search_cases(req, captcha_value, captcha_token)
